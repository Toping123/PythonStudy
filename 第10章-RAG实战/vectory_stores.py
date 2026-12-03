from langchain_chroma import Chroma
from langchain_community.embeddings import DashScopeEmbeddings

import config

class VectoryStoreService(object):
    def __init__(self, embedding):
        """
        构造
        :param embedding: 嵌入模型
        """
        self.embedding = embedding
        self.vector_store = Chroma(
            collection_name=config.collection_name,
            embedding_function=self.embedding,
            persist_directory=config.persist_directory,
        )

    def get_retriever(self):
        """返回向量检索器，方便加入chain"""
        return self.vector_store.as_retriever(search_kwargs={"k": config.similarity_threshold})


if __name__ == '__main__':
    retriever = VectoryStoreService(DashScopeEmbeddings(model=config.embedding_model_name)).get_retriever()
    res = retriever.invoke("我的体重135斤，尺码推荐")
    for item in res:
        print(f"{item}\n")
