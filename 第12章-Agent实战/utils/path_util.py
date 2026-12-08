import os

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