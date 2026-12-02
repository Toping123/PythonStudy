from dashscope import MultiModalConversation
from langchain_community.chat_models import ChatTongyi
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough

from vectory_stores import VectoryStoreService
import config


def print_prompt(prompt):
    print("-" * 20)
    print(prompt.to_string())
    print("-" * 20)
    return prompt


class RagService(object):
    def __init__(self):
        self.vector_service = VectoryStoreService(
            embedding=DashScopeEmbeddings(model=config.embedding_model_name),
        )
        self.prompt_template = ChatPromptTemplate.from_messages(
            [
                ("system", "以我提供的已知参考资料为主，简洁和专业地回答用户问题。参考资料:{context}"),
                ("user", "请回答用户提问:{input}"),
            ]
        )
        self.chat_model = ChatTongyi(model=config.chat_model_name)
        if config.chat_model_name == "qwen4-max":
            self.chat_model.client = MultiModalConversation
        self.chain = self.__get_chain()

    def __get_chain(self):
        """获取最终地执行链"""
        retriever = self.vector_service.get_retriever()

        def format_document(docs: list[Document]):
            """组装文档提示"""
            if not docs:
                return "无相关参考资料"

            formated_str = ""
            for doc in docs:
                formated_str += f"文档片段：{doc.page_content}\n文档元数据：{doc.metadata}\n\n"
            return formated_str

        chain = (
                {
                    "input": RunnablePassthrough(),
                    "context": retriever | format_document
                } | self.prompt_template | print_prompt | self.chat_model | StrOutputParser()
        )
        return chain


if __name__ == '__main__':
    res = RagService().chain.invoke("我身高172cm体重135斤，给我推荐尺码")
    print(res)
