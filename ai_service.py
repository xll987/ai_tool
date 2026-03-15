import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# 从.env文件中读取API KEY
api_key = os.getenv('ARK_API_KEY')

client = OpenAI(
    base_url="https://ark.cn-beijing.volces.com/api/v3",
    api_key=api_key,
)

def call_ai(image_url: str, text: str):
    """
    调用AI模型进行多模态分析（图片+文本）
    :param image_url: 图片URL
    :param text: 问题文本
    :return: AI响应对象
    """
    response = client.chat.completions.create(
        model="ep-20260314171157-ffs29",
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": image_url
                        }
                    },
                    {
                        "type": "text",
                        "text": text
                    },
                ],
            }
        ]
    )
    return response

def rewrite_text(text: str):
    """
    调用AI模型改写文本
    :param text: 原文
    :return: 改写后的文本
    """
    prompt = f"请改写这句话：{text}"
    response = client.chat.completions.create(
        model="ep-20260314171157-ffs29",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )
    return response.choices[0].message.content