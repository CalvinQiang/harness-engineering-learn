"""LLM 调用封装 — 统一的接口，支持 OpenAI 兼容 API"""

import json
from typing import Optional
from dataclasses import dataclass

from openai import OpenAI

from harness.config import LLMConfig


@dataclass
class ToolCall:
    """工具调用结果"""
    name: str
    arguments: dict
    result: str = ""


@dataclass
class LLMResponse:
    """LLM 响应"""
    content: str = ""
    tool_calls: list[ToolCall] = None
    usage: dict = None

    def __post_init__(self):
        if self.tool_calls is None:
            self.tool_calls = []


class LLM:
    """LLM 客户端封装"""

    def __init__(self, config: LLMConfig):
        self.config = config
        self.client = OpenAI(
            api_key=config.api_key,
            base_url=config.base_url,
        )

    def chat(
        self,
        messages: list[dict],
        tools: list[dict] = None,
        temperature: float = None,
    ) -> LLMResponse:
        """发送对话请求"""
        kwargs = {
            "model": self.config.model,
            "messages": messages,
            "temperature": temperature or self.config.temperature,
            "max_tokens": self.config.max_tokens,
        }
        if tools:
            kwargs["tools"] = tools
            kwargs["tool_choice"] = "auto"

        response = self.client.chat.completions.create(**kwargs)
        choice = response.choices[0]
        message = choice.message

        tool_calls = []
        if message.tool_calls:
            for tc in message.tool_calls:
                args = json.loads(tc.function.arguments) if tc.function.arguments else {}
                tool_calls.append(ToolCall(
                    name=tc.function.name,
                    arguments=args,
                ))

        return LLMResponse(
            content=message.content or "",
            tool_calls=tool_calls,
            usage=response.usage.model_dump() if response.usage else None,
        )
