import sys
from pathlib import Path

if __name__ == "__main__" and not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from utils.config_util import prompts_config
from utils.file_util import get_abs_path
from utils.log_util import log

def load_system_prompt():
    """加载系统提示词"""
    return load_prompts("system_prompt_path")

def load_rag_prompt():
    """加载rag提示词"""
    return load_prompts("rag_summarize_prompt_path")

def load_report_prompt():
    """加载报告提示词"""
    return load_prompts("report_prompt_path")


def load_prompts(prompt_path_name: str):
    """
    加载提示词
    :param prompt_path_name: 提示词路径名
    :return: 提示词
    """
    try:
        prompt_path = get_abs_path(prompts_config[prompt_path_name])
    except KeyError:
        log.error("在 YAML 中找不到提示词配置项 %s", prompt_path_name)
        raise

    try:
        with open(prompt_path, "r", encoding="utf-8") as prompt_file:
            return prompt_file.read()
    except Exception as exc:
        log.error("读取提示词失败（配置项 %s，路径 %s）：%s", prompt_path_name, prompt_path, exc)
        raise

if __name__ == '__main__':
    # print(load_system_prompt())
    print(load_rag_prompt())
    # print(load_report_prompt())
