"""Tests for harness core modules."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from harness.config import HarnessConfig, LLMConfig
from harness.llm import LLMResponse, ToolCall
from harness.tools import ToolRegistry


def test_config_defaults():
    """配置能正确创建默认值"""
    llm = LLMConfig()
    assert llm.model == "gpt-4o-mini"
    assert llm.temperature == 0.7


def test_tool_registry():
    """工具注册和调用"""
    reg = ToolRegistry()
    reg.register(
        name="echo",
        description="Echo back the input",
        parameters={"type": "object", "properties": {"text": {"type": "string"}}},
        handler=lambda text="": f"echo: {text}",
    )
    assert "echo" in reg.list_tools()
    assert reg.call("echo", {"text": "hello"}) == "echo: hello"
    assert reg.call("unknown", {}) == "Error: unknown tool 'unknown'"


def test_llm_response():
    """LLM 响应数据结构"""
    resp = LLMResponse(content="hello", tool_calls=[])
    assert resp.content == "hello"
    assert len(resp.tool_calls) == 0


if __name__ == "__main__":
    test_config_defaults()
    test_tool_registry()
    test_llm_response()
    print("✅ All tests passed!")
