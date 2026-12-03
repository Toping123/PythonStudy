from utils.MyFileChatMessageHistory import MyFileChatMessageHistory
import config


def get_history(session_id: str) -> MyFileChatMessageHistory:
    """
    获取聊天历史
    :param session_id:会话id
    :return: MyFileChatMessageHistory
    """
    return MyFileChatMessageHistory(session_id=session_id, store_path=config.chat_history)
