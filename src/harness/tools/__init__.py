"""工具系统 — Agent 可调用的工具定义和注册机制

Part 3+ 会完善这个模块，这里先搭好骨架。
"""

from typing import Callable


class ToolRegistry:
    """工具注册中心"""

    def __init__(self):
        self._tools: dict[str, dict] = {}

    def register(self, name: str, description: str, parameters: dict, handler: Callable):
        """注册一个工具"""
        self._tools[name] = {
            "name": name,
            "description": description,
            "parameters": parameters,
            "handler": handler,
        }

    def get_schemas(self) -> list[dict]:
        """获取所有工具的 OpenAI 格式 schema"""
        schemas = []
        for tool in self._tools.values():
            schemas.append({
                "type": "function",
                "function": {
                    "name": tool["name"],
                    "description": tool["description"],
                    "parameters": tool["parameters"],
                },
            })
        return schemas

    def call(self, name: str, arguments: dict) -> str:
        """调用一个工具"""
        if name not in self._tools:
            return f"Error: unknown tool '{name}'"
        handler = self._tools[name]["handler"]
        try:
            return handler(**arguments)
        except Exception as e:
            return f"Error: {e}"

    def list_tools(self) -> list[str]:
        """列出所有已注册工具名"""
        return list(self._tools.keys())


# 全局注册中心
registry = ToolRegistry()
