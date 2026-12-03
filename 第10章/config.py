md5_path = "./data/md5.txt"

# Chroma 集合名
collection_name = "rag"
# 数据库存储路径
persist_directory = "./data/chroma_db"

# spliter
chunk_size = 1000
chunk_overlap = 100
separators = ["\n\n", "\n", ".", "!", "?", " ", "? ", "! "]

# 最大免截取的字符串数量
max_not_split_char_number = 1000
# 搜索到匹配的数量
similarity_threshold = 2

# 嵌入向量模型
embedding_model_name = "text-embedding-v4"
chat_model_name = "qwen4-max"

# 聊天历史
chat_history = "./data/chat_history"

session_config = {
    "configurable": {
        "session_id": "user_001"
    }
}
