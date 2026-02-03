import os
import sys

from dotenv import load_dotenv

from agent_graph import run_agent_graph
from simple_chain import run_simple_chain
from simple_graph import run_simple_graph


def _ensure_api_key() -> None:
    if not os.environ.get("OPENAI_API_KEY"):
        raise RuntimeError(
            "缺少 OPENAI_API_KEY，请在 .env 中配置后再运行。"
        )


def main() -> None:
    load_dotenv()
    _ensure_api_key()

    if len(sys.argv) < 2:
        print("用法: python main.py [chain|graph|agent]")
        sys.exit(1)

    mode = sys.argv[1].strip().lower()
    if mode == "chain":
        run_simple_chain()
        return
    if mode == "graph":
        run_simple_graph()
        return
    if mode == "agent":
        run_agent_graph()
        return

    print("未知模式，请使用 chain、graph 或 agent")
    sys.exit(1)


if __name__ == "__main__":
    main()
