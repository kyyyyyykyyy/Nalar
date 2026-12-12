import platform
import psutil
import torch


def check_hardware() -> None:
    print("=" * 55)
    print("NALAR HARDWARE & CUDA DIAGNOSTIC")
    print("=" * 55)

    # 1. Cek OS & CPU
    print(f"OS           : {platform.system()} {platform.release()}")
    print(f"Python       : {platform.python_version()}")
    print(f"PyTorch      : {torch.__version__}")

    # 2. Cek RAM Sistem
    ram = psutil.virtual_memory()
    total_ram_gb = ram.total / (1024**3)
    avail_ram_gb = ram.available / (1024**3)
    print(f"System RAM   : {avail_ram_gb:.2f} GB tersedia dari {total_ram_gb:.2f} GB")

    # 3. Cek GPU NVIDIA RTX (CUDA)
    cuda_available = torch.cuda.is_available()
    print(f"CUDA Aktif   : {cuda_available}")

    if cuda_available:
        device_id = 0
        gpu_name = torch.cuda.get_device_name(device_id)
        free_vram, total_vram = torch.cuda.mem_get_info(device_id)
        print(f"GPU Device   : {gpu_name}")
        print(
            f"GPU VRAM     : {free_vram / (1024**3):.2f} GB bebas "
            f"dari {total_vram / (1024**3):.2f} GB"
        )

        # Tes operasi tensor ringan di VRAM dengan presisi FP16
        test_tensor = torch.randn((512, 512), device="cuda", dtype=torch.float16)
        _ = torch.matmul(test_tensor, test_tensor)
        print("FP16 Tensor  : BERHASIL dijalankan di VRAM RTX")
    else:
        print(
            "PERINGATAN   : CUDA tidak terdeteksi. Pastikan driver NVIDIA terpasang "
            "dan PyTorch versi cu124 terinstal."
        )
    print("=" * 55)


if __name__ == "__main__":
    check_hardware()