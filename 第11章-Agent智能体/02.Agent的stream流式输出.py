from langchain.agents import create_agent
from langchain_community.chat_models import ChatTongyi
from langchain_core.tools import tool


@tool(description="获取股价，传入股票名称，返回字符串信息")
def get_price(name: str) -> str:
    return f"股票{name}的价格是20元"


@tool(description="获取股票信息，传入股票名称，返回字符串信息")
def get_info(name: str) -> str:
    return f"股票{name},是一家港股上市公司，专注于互联网"


# qwen4-max 需要使用 DashScope 多模态接口。
model = ChatTongyi(model="qwen-plus")

agent = create_agent(
    model=model,
    tools=[get_price, get_info],
    system_prompt="你是一个智能助手，可以回答股票相关问题，记住请告知我思考过程，让我知道你为什么调用某个工具"
)

res = agent.stream(
    {"messages": [
        {"role": "user", "content": "小米集团股价多少，并介绍一下？"}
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
