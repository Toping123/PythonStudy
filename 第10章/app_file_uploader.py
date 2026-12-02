"""
基于streamlit完成网页上传服务
pip install streamlit
"""
from unittest import result

import streamlit as st
import time

from knowledge_base import KnowledgeBaseService

# 网页标题
st.title("知识库更新服务")

if "service" not in st.session_state:
    st.session_state["service"] = KnowledgeBaseService()

# file_uploader
uploader_file = st.file_uploader(
    label="请上传txt文件",
    type=["txt"],
    accept_multiple_files=False,  # 是否允许上传多个文件
)
if uploader_file is not None:
    # 提取文件信息
    file_name = uploader_file.name
    file_type = uploader_file.type
    file_size = uploader_file.size
    st.subheader(f"文件名：{file_name}")
    st.write(f"格式：{file_type}，大小：{round(file_size / 1024.0, 2)}KB")

    # 获取文件内容
    content = uploader_file.getvalue().decode("utf-8")
    st.write(content)

    with st.spinner("载入知识库中..."):
        time.sleep(1)
        result = st.session_state["service"].upload_by_str(content,file_name)
        st.write(result.message)
