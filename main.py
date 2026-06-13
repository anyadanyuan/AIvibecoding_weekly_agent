#!/usr/bin/env python3
"""
周报自动生成智能体
功能：读取工作内容文本，调用大模型生成结构化周报，保存至本地文件
"""

import argparse
import json
import os
import sys
import time
from datetime import datetime
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv()

LLM_API_KEY = os.getenv("LLM_API_KEY")
LLM_BASE_URL = os.getenv("LLM_BASE_URL", "https://api.siliconflow.cn/v1")
LLM_MODEL = os.getenv("LLM_MODEL", "deepseek-ai/DeepSeek-V3")

MAX_RETRIES = 3
RETRY_DELAY = 2
LLM_TIMEOUT = 60


def call_llm(prompt: str) -> str:
    """调用大模型API生成周报内容"""
    headers = {
        "Authorization": f"Bearer {LLM_API_KEY}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": LLM_MODEL,
        "messages": [
            {
                "role": "system",
                "content": "你是一位专业的周报整理助手。请将用户提供的工作内容整理成结构清晰的Markdown格式周报。",
            },
            {"role": "user", "content": prompt},
        ],
        "temperature": 0.7,
    }

    for attempt in range(MAX_RETRIES):
        try:
            resp = requests.post(
                f"{LLM_BASE_URL}/chat/completions",
                headers=headers,
                json=payload,
                timeout=LLM_TIMEOUT,
            )
            resp.raise_for_status()
            data = resp.json()
            return data["choices"][0]["message"]["content"]
        except requests.exceptions.RequestException as e:
            if attempt < MAX_RETRIES - 1:
                print(f"[警告] LLM请求失败，{RETRY_DELAY}秒后重试... ({e})")
                time.sleep(RETRY_DELAY)
            else:
                raise RuntimeError(f"LLM API调用失败: {e}")
    return ""


def build_prompt(content: str, title: str) -> str:
    """构建Prompt"""
    return f"""请根据以下工作内容，生成一份结构化的周报。

周报标题：{title}

工作内容：
{content}

请按以下格式输出Markdown周报：
# {title}

## 一、本周完成工作
（分点列出主要完成事项）

## 二、工作亮点与成果
（总结关键成果和亮点）

## 三、遇到的问题与解决方案
（如有则列出，无则写"无"）

## 四、下周计划
（根据本周工作推测下周计划，或写"待补充"）

## 五、需要协调与支持的事项
（如有则列出，无则写"无"）
"""


def main():
    parser = argparse.ArgumentParser(description="周报自动生成智能体")
    parser.add_argument("--input", "-i", required=True, help="工作内容输入文件路径")
    parser.add_argument("--title", "-t", default="周报", help="周报标题")
    parser.add_argument("--output", "-o", help="本地输出文件路径（可选，默认自动生成）")
    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        print(f"[错误] 输入文件不存在: {args.input}")
        sys.exit(1)

    content = input_path.read_text(encoding="utf-8").strip()
    if not content:
        print("[错误] 输入文件内容为空，请补充工作内容后重试。")
        sys.exit(1)

    print(f"[信息] 已读取输入文件，共 {len(content)} 字符")

    if not LLM_API_KEY:
        print("[错误] 未配置 LLM_API_KEY，请在 .env 文件中设置。")
        sys.exit(1)

    print("[信息] 正在调用大模型生成周报...")
    prompt = build_prompt(content, args.title)
    try:
        report = call_llm(prompt)
    except RuntimeError as e:
        print(f"[错误] {e}")
        sys.exit(1)

    print("[信息] 周报生成成功")

    if args.output:
        output_path = Path(args.output)
    else:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = Path(f"weekly_report_{timestamp}.md")

    output_path.write_text(report, encoding="utf-8")
    print(f"[信息] 已保存至: {output_path.absolute()}")

    print("[完成] 全部流程结束")


if __name__ == "__main__":
    main()