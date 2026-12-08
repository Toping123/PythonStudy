from langchain.agents import create_agent, AgentState
from langchain.agents.middleware import before_agent, after_agent, before_model, after_model, wrap_model_call, \
    wrap_tool_call
from langchain_community.chat_models import ChatTongyi
from langchain_core.tools import tool
from langgraph.runtime import Runtime


@tool(description="查询天气，传入城市名，返回天气字符串信息")
def get_weather(city_name: str) -> str:
    return "阴天"


"""
1. agent执行前
2. agent执行后
3. model执行前
4. model执行后
5. 工具执行中
6. 模型执行中
"""


@before_agent
def log_before_agent(state: AgentState, runtime: Runtime) -> None:
    print(f"[before agent]agent启动，并附带{len(state['messages'])}条消息")


@after_agent
def log_after_agent(state: AgentState, runtime: Runtime) -> None:
    print(f"[after agent]agent结束，并附带{len(state['messages'])}条消息")


@before_model
def log_before_model(state: AgentState, runtime: Runtime) -> None:
    print(f"[before model]模型即将被调用，并附带{len(state['messages'])}条消息")


@after_model
def log_after_model(state: AgentState, runtime: Runtime) -> None:
    print(f"[after model]模型调用结束，并附带{len(state['messages'])}条消息")


@wrap_model_call
def model_call_hook(request, handler):
    print("模型调用啦")
    return handler(request)


@wrap_tool_call
def monitor_tool(request, handler):
    print(f"工具执行：{request.tool_call['name']}")
    print(f"工具执行传参：{request.tool_call['args']}")
    return handler(request)


# qwen4-max 需要使用 DashScope 多模态接口。
model = ChatTongyi(model="qwen-plus")

agent = create_agent(
    model=model,
    tools=[get_weather],
    middleware=[log_before_agent, log_after_agent, log_before_model, log_after_model, model_call_hook, monitor_tool],
    system_prompt="你是一个智能助手，可以回答用户相关问题"
)

res = agent.stream(
    {"messages": [
        {"role": "user", "content": "今天深圳天气如何，怎么穿衣"}
    ]}
)

print("*******\n", res)
