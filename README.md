# 舆情分析 Agent

基于 LangChain 的实时舆情分析智能体，通过 Tavily 搜索获取最新网络信息，自动生成结构化舆情报告。

## 功能特性

- **实时搜索** — 通过 Tavily API 获取最新网络信息，不受模型知识截止日期限制
- **结构化报告** — 自动生成包含事件概述、最新进展、媒体焦点、网友反应、事件分析、结论的六部分报告
- **双 LLM 后端** — 支持 Google Gemini（云端）和 Ollama（本地）两种模型后端
- **可观测性** — 集成 LangSmith 追踪，方便调试和监控 Agent 决策过程

## 技术栈

| 层级 | 技术 |
|------|------|
| LLM 框架 | LangChain |
| LLM 模型 | Google Gemini / Ollama (Qwen3) |
| 搜索引擎 | Tavily Search API |
| 可观测性 | LangSmith |
| 包管理 | uv |
| 运行环境 | Python 3.11+ |

## 快速开始

### 1. 环境准备

确保已安装 Python 3.11+ 和 [uv](https://docs.astral.sh/uv/)。

### 2. 安装依赖

```bash
uv sync
```

### 3. 配置环境变量

在项目根目录创建 `.env` 文件：

```env
# Tavily 搜索 API（必需）
TAVILY_API_KEY=your_tavily_api_key

# Google Gemini（使用 main.py 时需要）
GOOGLE_API_KEY=your_google_api_key

# LangSmith 追踪（可选）
LANGSMITH_TRACING=true
LANGSMITH_ENDPOINT=https://api.smith.langchain.com
LANGSMITH_API_KEY=your_langsmith_api_key
LANGSMITH_PROJECT="agent-playground"
```

### 4. 运行

使用 Google Gemini：

```bash
uv run main.py
```

使用本地 Ollama（需先启动 Ollama 服务并拉取 qwen3:8b 模型）：

```bash
ollama pull qwen3:8b
uv run ollama_search.py
```

运行后输入关心的事件即可获取舆情分析报告，输入空行退出。

## 项目结构

```
.
├── main.py             # Gemini 版本入口
├── ollama_search.py    # Ollama 本地版本入口
├── pyproject.toml      # 项目配置与依赖
├── uv.lock             # 依赖锁定文件
├── .env                # 环境变量（需自行创建）
└── .python-version     # Python 版本约束
```
