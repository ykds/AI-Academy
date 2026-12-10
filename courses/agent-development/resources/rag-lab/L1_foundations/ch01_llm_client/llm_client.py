"""
第 1 章实战：通用 LLMClient（兼容 DeepSeek / OpenAI / 本地 Ollama）
核心能力：
1. 基础对话 + Token 用量统计
2. 流式输出（Streaming）
3. 结构化输出（JSON Mode + Pydantic 校验 + 校验失败自动重试）
"""

from __future__ import annotations

import json
import os
from dataclasses import dataclass
from typing import Iterator, TypeVar

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, ValidationError

load_dotenv()

T = TypeVar("T", bound=BaseModel)


@dataclass
class ChatResult:
    content: str
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int


class LLMClient:
    def __init__(
        self,
        api_key: str | None = None,
        base_url: str | None = None,
        model: str | None = None,
    ) -> None:
        self.api_key = api_key or os.getenv("DEEPSEEK_API_KEY")
        self.base_url = base_url or os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com")
        self.model = model or os.getenv("DEEPSEEK_MODEL", "deepseek-chat")

        if not self.api_key:
            raise ValueError("未检测到 DEEPSEEK_API_KEY，请先在项目根目录创建 .env 文件并填入密钥。")

        self.client = OpenAI(api_key=self.api_key, base_url=self.base_url)

    def chat(
        self,
        messages: list[dict[str, str]],
        temperature: float = 0.7,
        max_tokens: int | None = None,
    ) -> ChatResult:
        """同步对话，返回文本内容与 Token 消耗。"""
        resp = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
        )
        usage = resp.usage
        return ChatResult(
            content=resp.choices[0].message.content or "",
            prompt_tokens=usage.prompt_tokens if usage else 0,
            completion_tokens=usage.completion_tokens if usage else 0,
            total_tokens=usage.total_tokens if usage else 0,
        )

    def chat_stream(
        self,
        messages: list[dict[str, str]],
        temperature: float = 0.7,
    ) -> Iterator[str]:
        """流式对话，逐块产出文本（降低首字延迟 TTFT）。"""
        stream = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=temperature,
            stream=True,
        )
        for chunk in stream:
            delta = chunk.choices[0].delta.content
            if delta:
                yield delta

    def chat_structured(
        self,
        messages: list[dict[str, str]],
        response_model: type[T],
        temperature: float = 0.0,
        max_retries: int = 2,
    ) -> tuple[T, ChatResult]:
        """
        生产级结构化输出（跨 DeepSeek / OpenAI / Qwen / Ollama 通用方案）：
        1. 将 Pydantic JSON Schema 注入 System Prompt
        2. 开启 response_format={"type": "json_object"}
        3. 用 Pydantic 严格校验；若字段缺失或类型不对，将报错回传模型自动重试
        """
        schema_str = json.dumps(response_model.model_json_schema(), ensure_ascii=False)
        schema_instruction = (
            "你必须严格只输出一个合法的 JSON 对象，不要包含 Markdown 代码块或任何额外解释。\n"
            f"输出必须严格符合以下 JSON Schema：\n{schema_str}"
        )

        # 不修改调用方传入的原始 messages
        working_messages = [{"role": "system", "content": schema_instruction}, *messages]

        last_error: Exception | None = None
        for attempt in range(max_retries + 1):
            resp = self.client.chat.completions.create(
                model=self.model,
                messages=working_messages,
                temperature=temperature,
                response_format={"type": "json_object"},
            )
            raw_text = resp.choices[0].message.content or ""
            usage = resp.usage
            result = ChatResult(
                content=raw_text,
                prompt_tokens=usage.prompt_tokens if usage else 0,
                completion_tokens=usage.completion_tokens if usage else 0,
                total_tokens=usage.total_tokens if usage else 0,
            )

            try:
                parsed = response_model.model_validate_json(raw_text)
                return parsed, result
            except ValidationError as exc:
                last_error = exc
                if attempt < max_retries:
                    # 生产技巧：把 Pydantic 精确报错喂回模型让它自修复
                    working_messages.append({"role": "assistant", "content": raw_text})
                    working_messages.append(
                        {
                            "role": "user",
                            "content": f"上一次输出的 JSON 校验失败，错误如下：\n{exc}\n请修复并重新只输出合法 JSON。",
                        }
                    )

        raise RuntimeError(f"结构化输出在重试 {max_retries} 次后仍校验失败：{last_error}")
