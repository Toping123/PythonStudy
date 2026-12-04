from langchain.agents import create_agent
from langchain_community.chat_models import ChatTongyi
from langchain_core.tools import tool


@tool(description="查询天气")
def get_weather() -> str:
    return "阴天"


# qwen4-max 需要使用 DashScope 多模态接口。
model = ChatTongyi(model="qwen-plus")

agent = create_agent(
    model=model,
    tools=[get_weather],
    system_prompt="你是一个聊天助手，可以回答用户问题"
)

res = agent.invoke(
    {"messages": [
        {"role": "user", "content": "明天深圳天气如何？"}
    ]}
)

for msg in res["messages"]:
    print(f"{type(msg).__name__}: {msg.content}")
