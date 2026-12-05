"""数据/模型下载脚本示例。

把数据集和模型权重的下载逻辑固化成脚本，
这样仓库里不用存大文件，别人克隆后跑这个脚本即可复现。
"""
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent / "data"
MODELS_DIR = Path(__file__).parent.parent / "models"


def download_dataset():
    DATA_DIR.mkdir(exist_ok=True)
    # 示例：从 Hugging Face 下载数据集
    # from datasets import load_dataset
    # ds = load_dataset("你的数据集")
    # ds.save_to_disk(DATA_DIR / "train")
    print(f"TODO: 实现数据集下载 -> {DATA_DIR}")


def download_model():
    MODELS_DIR.mkdir(exist_ok=True)
    # 示例：从 Hugging Face 下载模型
    # from huggingface_hub import snapshot_download
    # snapshot_download("模型ID", local_dir=MODELS_DIR / "your-model")
    print(f"TODO: 实现模型下载 -> {MODELS_DIR}")


if __name__ == "__main__":
    download_dataset()
    download_model()
