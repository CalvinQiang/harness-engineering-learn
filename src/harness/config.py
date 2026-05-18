"""配置管理 — 从环境变量和 .env 文件加载配置"""

import os
from pathlib import Path
from dataclasses import dataclass, field


@dataclass
class LLMConfig:
    """LLM 调用配置"""
    api_key: str = ""
    base_url: str = "https://api.openai.com/v1"
    model: str = "gpt-4o-mini"
    temperature: float = 0.7
    max_tokens: int = 4096


@dataclass
class HarnessConfig:
    """Harness 系统总配置"""
    llm: LLMConfig = field(default_factory=LLMConfig)
    project_root: Path = field(default_factory=lambda: Path(__file__).parent.parent.parent)

    @classmethod
    def from_env(cls) -> "HarnessConfig":
        """从环境变量加载配置"""
        # 尝试加载 .env 文件
        env_file = cls.project_root / ".env"
        if env_file.exists():
            _load_dotenv(env_file)

        llm = LLMConfig(
            api_key=os.getenv("OPENAI_API_KEY") or os.getenv("OPENROUTER_API_KEY", ""),
            base_url=os.getenv("LLM_BASE_URL", "https://api.openai.com/v1"),
            model=os.getenv("LLM_MODEL", "gpt-4o-mini"),
            temperature=float(os.getenv("LLM_TEMPERATURE", "0.7")),
            max_tokens=int(os.getenv("LLM_MAX_TOKENS", "4096")),
        )
        return cls(llm=llm)


def _load_dotenv(path: Path):
    """简单加载 .env 文件（不依赖 python-dotenv）"""
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if "=" in line:
            key, _, value = line.partition("=")
            key = key.strip()
            value = value.strip().strip("'\"")
            os.environ.setdefault(key, value)
