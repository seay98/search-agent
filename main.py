from dotenv import load_dotenv
from datetime import datetime
from langchain.agents import create_agent
from langchain_tavily import TavilySearch
from langchain_google_genai import ChatGoogleGenerativeAI

# 确保环境变量已经设置：
# OPENAI_API_KEY="..."
# TAVILY_API_KEY="..."
load_dotenv()  # 从 .env 文件加载环境变量

# -----------------------------
# Utility: normalize LLM output
# -----------------------------
def extract_text_from_ai_message(msg):
    """
    兼容 Gemini / OpenAI / Claude 的最终文本提取
    """
    if isinstance(msg.content, str):
        return msg.content

    if isinstance(msg.content, list):
        texts = []
        for part in msg.content:
            if isinstance(part, dict) and part.get("type") == "text":
                texts.append(part.get("text", ""))
        return "\n".join(texts)

    return ""


def main():
    # =========================
    # 1) 初始化 Gemini 模型
    # =========================
    model = ChatGoogleGenerativeAI(
        # model="gemini-3-pro-preview",
        model="gemini-3-flash-preview",
        temperature=0.1,  # Gemini 3.0+ defaults to 1.0
        max_tokens=None,
        timeout=None,
        max_retries=5,
        # other params...
    )


    # =========================
    # 2) 初始化 Tavily 搜索工具
    # =========================
    # max_results 控制返回的结果数量
    tavily_search = TavilySearch(
        max_results=5,
        topic="general",              # 可选：general/news/finance 等
    )

    # =========================
    # 3) 构建 Agent（带工具）
    # =========================
    now = datetime.now()
    system_prompt = f"""
    你是一个可以访问实时网络信息的舆情分析专家。
    当用户提出一个事件时，你需要书写一篇关于这个事件最新进展的舆情报告。
    所有内容必须基于你调用 Tavily 搜索工具获取的最新网络信息和数据。
    请确保你的回答基于最新的网络信息，并且提供详细的分析和见解。
    当前时间：{now:%Y-%m-%d %H:%M:%S}，如果搜索结果显示某事发生在你的知识截止期之后，这不属于‘幻觉’，而是‘新发生的真实事件’。
    报告至少包含以下几个部分：
    1. 事件概述：简要介绍事件的背景和基本情况。
    2. 最新进展：基于 Tavily 搜索工具获取的最新信息，详细描述事件的最新发展。
    3. 媒体焦点：分析当前媒体对该事件的关注点和报道倾向。
    4. 网友反应：总结网友对该事件的主要观点和情绪倾向。
    5. 事件分析：基于以上信息，提供你对事件的分析和见解。
    6. 结论：总结事件的当前状态和未来可能的发展趋势。
    """ 
    agent = create_agent(
        model=model,
        tools=[tavily_search],
        system_prompt=system_prompt,
    )

    # =========================
    # 4) 使用 Agent
    # =========================
    while True:
        user_query = input("\n关心的事件：").strip()
        if not user_query:
            break

        # 调用 agent.invoke 运行
        response = agent.invoke({
            "messages": [{"role": "user", "content": user_query}]
        })

        # agent.invoke 返回整个消息状态，最后一个消息通常是回答
        last_msg = response["messages"][-1]
        print("\n🔍 Agent 回答：")
        if last_msg.type == "ai":
            print(extract_text_from_ai_message(last_msg))
        else:
            print(f"[{type(last_msg).__name__}]", last_msg)

if __name__ == "__main__":
    main()
