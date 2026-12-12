import io
import os
import re
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
from fastapi import UploadFile, HTTPException

MAX_UPLOAD_MB = int(os.getenv("MAX_UPLOAD_SIZE_MB", "15"))
MAX_UPLOAD_BYTES = MAX_UPLOAD_MB * 1024 * 1024
MAX_EXTRACTED_CHARS = 75000

NATIVE_BINARY_MIMES = {
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".webp": "image/webp",
    ".gif": "image/gif",
    ".pdf": "application/pdf",
    ".mp3": "audio/mpeg",
    ".wav": "audio/wav",
    ".m4a": "audio/mp4",
    ".ogg": "audio/ogg",
    ".mp4": "video/mp4",
    ".webm": "video/webm",
}

OFFICE_EXTENSIONS = {".docx", ".pptx", ".xlsx", ".odt"}


def _extract_xml_text(xml_bytes: bytes) -> str:
    root = ET.fromstring(xml_bytes)
    texts = [elem.text.strip() for elem in root.iter() if elem.text and elem.text.strip()]
    return " ".join(texts)


def _extract_docx(raw_bytes: bytes) -> str:
    with zipfile.ZipFile(io.BytesIO(raw_bytes)) as zf:
        paragraphs: list[str] = []
        target_files = [
            name for name in zf.namelist()
            if name.startswith("word/") and name.endswith(".xml")
            and any(k in name for k in ("document", "header", "footer", "footnotes"))
        ]
        for name in sorted(target_files):
            root = ET.fromstring(zf.read(name))
            for elem in root.iter():
                tag = elem.tag.split("}")[-1]
                if tag == "p":
                    line = "".join(t.text for t in elem.iter() if t.text)
                    if line.strip():
                        paragraphs.append(line.strip())
        return "\n".join(paragraphs)


def _extract_pptx(raw_bytes: bytes) -> str:
    with zipfile.ZipFile(io.BytesIO(raw_bytes)) as zf:
        slides = sorted(
            name for name in zf.namelist()
            if re.match(r"^ppt/slides/slide\d+\.xml$", name)
        )
        output: list[str] = []
        for idx, slide_name in enumerate(slides, start=1):
            slide_text = _extract_xml_text(zf.read(slide_name))
            if slide_text:
                output.append(f"--- Slide {idx} ---\n{slide_text}")
        return "\n\n".join(output)


def _extract_xlsx(raw_bytes: bytes) -> str:
    with zipfile.ZipFile(io.BytesIO(raw_bytes)) as zf:
        shared_strings: list[str] = []
        if "xl/sharedStrings.xml" in zf.namelist():
            ss_root = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in ss_root.iter():
                if si.tag.split("}")[-1] == "si":
                    shared_strings.append("".join(t.text for t in si.iter() if t.text))

        sheets = sorted(
            name for name in zf.namelist()
            if re.match(r"^xl/worksheets/sheet\d+\.xml$", name)
        )
        output: list[str] = []
        for idx, sheet_name in enumerate(sheets, start=1):
            root = ET.fromstring(zf.read(sheet_name))
            rows_text: list[str] = []
            for row in root.iter():
                if row.tag.split("}")[-1] != "row":
                    continue
                vals: list[str] = []
                for cell in row:
                    if cell.tag.split("}")[-1] != "c":
                        continue
                    cell_type = cell.attrib.get("t", "")
                    val_elem = next((c for c in cell if c.tag.split("}")[-1] == "v"), None)
                    if val_elem is not None and val_elem.text is not None:
                        if cell_type == "s" and val_elem.text.isdigit():
                            s_idx = int(val_elem.text)
                            vals.append(shared_strings[s_idx] if s_idx < len(shared_strings) else val_elem.text)
                        else:
                            vals.append(val_elem.text)
                if vals:
                    rows_text.append(" | ".join(vals))
            if rows_text:
                output.append(f"--- Sheet {idx} ---\n" + "\n".join(rows_text))
        return "\n\n".join(output)


def _extract_office_or_zip(ext: str, raw_bytes: bytes) -> str:
    if ext == ".docx":
        return _extract_docx(raw_bytes)
    if ext == ".pptx":
        return _extract_pptx(raw_bytes)
    if ext == ".xlsx":
        return _extract_xlsx(raw_bytes)
    if ext == ".odt":
        with zipfile.ZipFile(io.BytesIO(raw_bytes)) as zf:
            if "content.xml" in zf.namelist():
                return _extract_xml_text(zf.read("content.xml"))
    if ext == ".zip":
        with zipfile.ZipFile(io.BytesIO(raw_bytes)) as zf:
            entries = [n for n in zf.namelist() if not n.endswith("/")]
            summary = ["Daftar file dalam arsip ZIP: " + ", ".join(entries[:50])]
            for name in entries[:15]:
                sub_ext = Path(name).suffix.lower()
                if sub_ext in {".py", ".js", ".ts", ".md", ".txt", ".json", ".csv", ".sql", ".html", ".css", ".cpp", ".java"}:
                    content = zf.read(name).decode("utf-8", errors="replace")[:8000]
                    summary.append(f"\n=== {name} ===\n{content}")
            return "\n".join(summary)
    return ""


async def validate_and_read_upload(upload: UploadFile) -> dict:
    """Membaca berbagai format dokumen, kode, media, dan arsip secara aman."""
    if not upload.filename:
        raise HTTPException(status_code=400, detail="Nama file tidak valid.")

    raw_bytes = await upload.read()
    if len(raw_bytes) == 0:
        raise HTTPException(status_code=400, detail="File yang diunggah kosong.")

    if len(raw_bytes) > MAX_UPLOAD_BYTES:
        raise HTTPException(
            status_code=413,
            detail=f"Ukuran file melebihi batas maksimal {MAX_UPLOAD_MB} MB.",
        )

    ext = Path(upload.filename).suffix.lower()

    # 1. File Multimedia & PDF (Native Gemini Multimodal)
    if ext in NATIVE_BINARY_MIMES:
        return {
            "kind": "binary",
            "filename": upload.filename,
            "mime_type": NATIVE_BINARY_MIMES[ext],
            "data": raw_bytes,
        }

    # 2. Dokumen Microsoft Office (.docx, .pptx, .xlsx, .odt) & Arsip (.zip)
    if ext in OFFICE_EXTENSIONS or ext == ".zip":
        try:
            extracted = _extract_office_or_zip(ext, raw_bytes).strip()
        except Exception as exc:
            raise HTTPException(status_code=400, detail=f"Gagal membaca isi file {ext}: {exc}") from exc

        if not extracted:
            raise HTTPException(status_code=400, detail=f"Tidak ada teks yang dapat dibaca dari {upload.filename}.")

        return {
            "kind": "text",
            "filename": upload.filename,
            "mime_type": "text/plain",
            "text": extracted[:MAX_EXTRACTED_CHARS],
        }

    # 3. Semua File Teks, Kode, Log, Konfigurasi, atau Data (Fallback UTF-8 Universal)
    if b"\x00" not in raw_bytes[:2048]:
        text_content = raw_bytes.decode("utf-8", errors="replace").strip()
        if text_content:
            return {
                "kind": "text",
                "filename": upload.filename,
                "mime_type": "text/plain",
                "text": text_content[:MAX_EXTRACTED_CHARS],
            }

    raise HTTPException(
        status_code=415,
        detail=f"File biner '{ext or upload.filename}' tidak dapat dibaca sebagai teks atau media.",
    )