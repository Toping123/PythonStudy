import yaml

from utils.file_util import get_abs_path


def load_config(config_path: str, encoding="utf-8"):
    """
    获取配置项
    :param config_path: 配置路径
    :param encoding: 编码 默认utf-8
    :return: 配置
    """
    with open(config_path, "r", encoding=encoding) as f:
        return yaml.load(f, Loader=yaml.FullLoader)


rag_config = load_config(get_abs_path("config/rag.yml"))
chroma_config = load_config(get_abs_path("config/chroma.yml"))
prompts_config = load_config(get_abs_path("config/prompts.yml"))
agent_config = load_config(get_abs_path("config/agent.yml"))

if __name__ == '__main__':
    print(agent_config["chat_model_name"])
