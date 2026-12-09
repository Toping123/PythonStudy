import hashlib
import os

from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_core.documents import Document

from utils.log_util import log

def get_project_root()->str:
    """
    获取工程所在的根目录
    :return: 工程所在的根目录
    """
    # 当前文件的绝对路径
    current_file = os.path.abspath(__file__)
    current_dir = os.path.dirname(current_file)
    # 获取工程根目录
    project_root = os.path.dirname(current_dir)
    return project_root

def get_abs_path(relative_path:str)->str:
    """
    通过相对路径，获取绝对路径
    :param relative_path: 相对路径
    :return: 绝对路径
    """
    project_path = get_project_root()
    return os.path.join(project_path, relative_path)


def get_file_md5_hex(file_path: str) -> str | None:
    """
    获取文件的md5值
    :param file_path: 文件路径
    :return: 文件的md5值
    """
    if not os.path.exists(file_path):
        log.error(f"md5计算文件{file_path}不存在")
        return None

    if not os.path.isfile(file_path):
        log.error(f"md5计算文件{file_path}不是一个文件")
        return None

    md5_obj = hashlib.md5()

    chunk_size = 4 * 1024  # 4KB分片，避免文件过大
    try:
        with open(file_path, 'rb') as f:
            while chunk := f.read(chunk_size):
                md5_obj.update(chunk)
            md5_hex = md5_obj.hexdigest()
            return md5_hex
    except Exception as e:
        log.error(f"计算文件{file_path}md5失败", str(e))
        return None


def list_dir_with_allowed_type(file_path: str, allowed_types: tuple[str]) -> tuple[str] | None:
    """
    列出文件路径下的所有指定类型的文件列表
    :param file_path: 指定文件路径
    :param allowed_types: 指令文件类型
    :return: 文件列表
    """
    files = []
    if not os.path.isdir(file_path):
        log.error(f"list_dir_with_allowed_type {file_path}不是一个文件夹")
        return None

    for f in os.listdir(file_path):
        if f.endswith(allowed_types):
            files.append(os.path.join(file_path, f))
    return tuple(files)


def pdf_loader(file_path: str, pwd: str | None = None) -> list[Document]:
    """
    pdf加载
    :param file_path: 文件路径
    :param pwd: 文件密码
    :return: 加载的pdf
    """
    return PyPDFLoader(file_path, pwd).load()


def text_loader(file_path: str) -> list[Document]:
    """
    文本加载
    :param file_path:文件路径
    :return:加载到的文本
    """
    return TextLoader(file_path).load()
