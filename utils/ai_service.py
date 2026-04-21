import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

SYSTEM_PROMPT = (
    "你是一位专业的中国金融分析师，熟悉A股市场、宏观经济、财务分析和投资策略。"
    "请用简洁专业的中文回答用户的金融问题，必要时给出数据支撑和风险提示。"
)


def get_client() -> OpenAI:
    api_key = os.getenv("DEEPSEEK_API_KEY", "")
    if not api_key:
        raise ValueError("未找到 DEEPSEEK_API_KEY，请在 .env 文件中配置")
    return OpenAI(api_key=api_key, base_url="https://api.deepseek.com")


def chat(messages: list) -> str:
    client = get_client()
    resp = client.chat.completions.create(
        model="deepseek-chat",
        messages=[{"role": "system", "content": SYSTEM_PROMPT}] + messages,
    )
    return resp.choices[0].message.content
