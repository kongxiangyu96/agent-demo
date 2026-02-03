# LangChain + LangGraph 项目模板

这是一个基于 **LangChain** 和 **LangGraph** 的最小可运行项目模板，包含一个简单的链和一个基础图工作流示例，方便你快速启动实验与开发。

## 目录结构

```
agent-demo/
  README.md
  requirements.txt
  pyproject.toml
  main.py
  simple_chain.py
  simple_graph.py
  agent_graph.py
  tools.py
  .env.example
```

## 环境准备

1. 创建并激活虚拟环境（可选）
2. 安装依赖：

```bash
pip install -r requirements.txt
```

3. 配置环境变量：

```bash
cp .env.example .env
```

然后在 `.env` 中填写你的 `OPENAI_API_KEY`。

## 运行示例

运行链示例：

```bash
python main.py chain
```

运行图示例：

```bash
python main.py graph
```

运行 Agent + 工具示例：

```bash
python main.py agent
```

## 说明

- 你可以从 `simple_chain.py` 开始扩展更复杂的链式逻辑
- 你可以从 `simple_graph.py` 扩展图节点与分支
- 你可以从 `agent_graph.py` 与 `tools.py` 扩展工具调用与 Agent 行为

