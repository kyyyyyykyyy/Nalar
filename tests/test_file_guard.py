import io
import zipfile
import pytest
from fastapi import UploadFile
from core.file_guard import validate_and_read_upload


@pytest.mark.anyio
async def test_read_python_and_docx_upload():
    py_file = UploadFile(filename="sample.py", file=io.BytesIO(b"def add(a, b):\n    return a + b\n"))
    py_res = await validate_and_read_upload(py_file)
    assert py_res["kind"] == "text"
    assert "def add" in py_res["text"]

    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as zf:
        zf.writestr(
            "word/document.xml",
            '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body><w:p><w:r><w:t>Proposal Penelitian Nalar</w:t></w:r></w:p></w:body></w:document>',
        )
    buf.seek(0)
    docx_file = UploadFile(filename="PROPOSAL.docx", file=buf)
    docx_res = await validate_and_read_upload(docx_file)
    assert docx_res["kind"] == "text"
    assert "Proposal Penelitian Nalar" in docx_res["text"]