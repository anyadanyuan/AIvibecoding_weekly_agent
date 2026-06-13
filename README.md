# 周报自动生成智能体

## 项目简介

一个基于 CLI 的 AI 智能体应用，能够自动读取工作内容文本，调用大模型生成结构化周报，并保存为本地 Markdown 文件。

## 功能特性

- **智能生成**：调用大模型 API，将零散工作内容整理为结构化 Markdown 周报
- **本地保存**：自动保存至本地 Markdown 文件
- **异常处理**：输入校验、API 失败重试、配置缺失提示
- **CLI 交互**：完整的命令行参数支持，适合脚本化调用

## 快速开始

### 1. 克隆仓库

```bash
git clone <your-repo-url>
cd weekly-agent
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 运行

```bash
# 基础用法：生成周报并自动保存至本地文件
python main.py -i tests/sample_input.txt -t "第5周周报"

# 指定输出路径
python main.py -i tests/sample_input.txt -t "测试周报" -o output.md
```

## 命令行参数

| 参数 | 简写 | 说明 | 必填 |
|------|------|------|------|
| `--input` | `-i` | 工作内容输入文件路径 | 是 |
| `--title` | `-t` | 周报标题 | 否（默认"周报"） |
| `--output` | `-o` | 本地输出文件路径 | 否（默认自动生成文件名） |

## 环境变量配置

| 变量名 | 说明 | 必填 |
|--------|------|------|
| `LLM_API_KEY` | 大模型 API Key | 是 |
| `LLM_BASE_URL` | 大模型 API 基础地址 | 否（默认硅基流动） |
| `LLM_MODEL` | 模型名称 | 否（默认 DeepSeek-V3） |

## 项目结构

```
weekly-agent/
├── main.py              # 核心 CLI 脚本
├── .env.example         # 环境变量模板
├── requirements.txt     # Python 依赖
├── README.md            # 项目说明
├── docs/
│   ├── design.md        # 功能模块设计文档
│   └── reflection.md    # 开发反思总结
└── tests/
    ├── sample_input.txt # 测试输入样例
    └── test_run.sh      # 自动化测试脚本
```

## 技术栈

- **语言**：Python 3.8+
- **依赖**：requests, python-dotenv
- **API**：OpenAI 兼容格式大模型 API

## 许可证

MIT