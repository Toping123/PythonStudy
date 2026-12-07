from langchain.agents import create_agent
from langchain_community.chat_models import ChatTongyi
from langchain_core.tools import tool


@tool(description="获取身高，返回整数，单位cm")
def get_height() -> int:
    return 172


@tool(description="获取体重，返回整数，单位kg")
def get_weight() -> int:
    return 68


# qwen4-max 需要使用 DashScope 多模态接口。
model = ChatTongyi(model="qwen-plus")

agent = create_agent(
    model=model,
    tools=[get_height, get_weight],
    system_prompt="你是一个智能助手，可以回答用户相关问题，严格遵循ReAct框架，且每轮只调用一个工具，并告知你的思考过程，工具的调用原因，按思考、行动、观察三个结构告知我"
)

res = agent.stream(
    {"messages": [
        {"role": "user", "content": "计算我的BMI"}
    ]},
    stream_mode="values"
)

for chunk in res:
    latest_msg = chunk["messages"][-1]
    if latest_msg.content:
        print(f"{type(latest_msg).__name__}:{str(latest_msg.content).strip()}")

    try:
        if latest_msg.tool_calls:
            print(f"工具调用：{[tc['name'] for tc in latest_msg.tool_calls]}")
    except AttributeError as e:
        pass
