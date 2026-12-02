"""
知识库
"""
import hashlib
import os
from datetime import datetime

from langchain_chroma import Chroma
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

import config


def check_md5(md5_str: str):
    """
    检查传入的md5字符串是否已经被处理过了
    :param md5_str: md5字符串
    :return: 是否已经被处理过
    """
    if not os.path.exists(config.md5_path):
        open(config.md5_path, 'w', encoding='utf-8').close()
        return False
    else:
        for line in open(config.md5_path, 'r', encoding='utf-8').readlines():
            line = line.strip()
            if line == md5_str:
                return True
        return False


def save_md5(md5_str: str):
    """
    将传入的md5字符串记录在文件进行保存
    :param md5_str: md5字符串
    :return: None
    """
    # a表示追加
    with open(config.md5_path, 'a', encoding='utf-8') as f:
        f.write(md5_str + '\n')


def get_str_md5(input_str: str, encoding='utf-8'):
    """
    将传入的字符串转成md5字符串
    :param input_str: 字符串
    :param encoding:  编码，默认utf-8
    :return: 生成的md5字符串
    """
    str_bytes = input_str.encode(encoding)
    # 创建md5对象
    md5_obj = hashlib.md5(str_bytes)
    md5_obj.update(str_bytes)
    md5_str = md5_obj.hexdigest()
    print(f"{input_str} 的md5值为 {md5_str}")
    return md5_str


class KnowledgeBaseService(object):
    def __init__(self):
        # 文件夹不存在则创建，存在就跳过
        os.makedirs(config.persist_directory, exist_ok=True)
        self.chroma = Chroma(
            collection_name=config.collection_name,
            embedding_function=DashScopeEmbeddings(model=config.embedding_model_name),
            persist_directory=config.persist_directory,  # 数据库存储路径
        )
        self.spliter = RecursiveCharacterTextSplitter(
            chunk_size=config.chunk_size,  # 分割后的文本最大长度
            chunk_overlap=config.chunk_overlap,  # 连续文本段的字符重叠数量
            separators=config.separators,  # 是用python自带的len函数做长度统计的依据
            length_function=len,
        )

    def upload_by_str(self, data: str, filename: str):
        """
        将传入的字符串进行向量化，并存进向量库
        :param data: 字符串数据
        :param filename: 向量库文件
        :return: 是否成功
        """
        md5_hex = get_str_md5(data)
        if check_md5(md5_hex):
            message = "跳过，内容已存在知识库中"
            print(message)
            return Result(False, message)

        if len(data) > config.max_not_split_char_number:
            knowledge_chunks = self.spliter.split_text(data)
        else:
            knowledge_chunks = [data]

        metadata = {
            "source": filename,
            "create_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "operator": "Toping"
        }

        self.chroma.add_texts(
            texts=knowledge_chunks,
            metadatas=[metadata for _ in range(len(knowledge_chunks))],
        )

        save_md5(md5_hex)
        message = "内容已经成功载入向量库"
        print(message)
        return Result(True, message)


class Result(object):
    def __init__(self, success: bool, message: str):
        self.success = success
        self.message = message


if __name__ == '__main__':
    service = KnowledgeBaseService()
    service.upload_by_str("Toping", "testfile")
