# ScriptMate

🤖 **你的智能脚本伙伴** - 让命令行协作如伙伴般默契

[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![PyPI version](https://badge.fury.io/py/scriptmate.svg)](https://badge.fury.io/py/scriptmate)

## 项目概述

ScriptMate 是你的智能脚本伙伴，让命令行协作如伙伴般默契。它能够理解自然语言描述并生成相应的 shell 命令，无论你是初学者还是经验丰富的开发者，ScriptMate 都能帮助你快速找到并执行正确的命令。

## ✨ 核心特性

- 🤖 **自然语言理解**: 支持自然语言描述，智能理解用户意图
- 🔧 **跨平台支持**: 支持 Windows、macOS 和 Linux 系统
- 🛡️ **安全执行**: 执行前需要用户确认，确保系统安全
- 📝 **详细解释**: 提供命令的详细解释和推理过程
- ⚙️ **灵活配置**: 支持多种大模型服务提供商
- 🎨 **美观界面**: 彩色输出和图标提示，提升用户体验
- 📊 **历史记录**: 跟踪和回顾已执行的命令
- 🔍 **预览模式**: 支持预览命令而不执行

## 🚀 安装方式

### 使用 pip 安装

```bash
pip install scriptmate
```

### 使用 uv 安装

```bash
uv add scriptmate
```

### 从源码安装

```bash
git clone https://github.com/your-username/scriptmate.git
cd scriptmate
uv sync
uv pip install -e .
```

## 🎯 快速开始

### 1. 首次配置

首次使用时，ScriptMate 会引导你完成配置：

```bash
scriptmate generate "查询当前登录用户"
```

系统会提示你输入：
- **API Key**: 大模型服务的 API 密钥
- **模型名称**: 如 `gpt-3.5-turbo`、`gpt-4`
- **Base URL**: 如 `https://api.openai.com/v1`

### 2. 基本使用

```bash
# 生成并执行命令
scriptmate generate "查询当前登录用户"
scriptmate generate "列出当前目录文件"
scriptmate generate "查看磁盘使用情况"

# 预览模式（仅生成命令，不执行）
scriptmate generate --dry-run "查找所有Python文件"

# 自动确认执行
scriptmate generate -y "显示系统时间"
```

### 3. 配置管理

```bash
# 查看当前配置
scriptmate config show

# 重新设置配置
scriptmate config setup

# 测试配置连接
scriptmate config test

# 重置配置
scriptmate config reset
```

### 4. 系统信息

```bash
# 显示版本信息
scriptmate --version

# 显示系统信息
scriptmate info

# 显示命令历史
scriptmate history
```

## 📋 使用示例

```bash
# 文件操作
scriptmate generate "递归查找所有.py文件"
scriptmate generate "显示当前目录文件权限"
scriptmate generate "将文件夹压缩为zip"

# 系统监控
scriptmate generate "显示内存使用情况"
scriptmate generate "列出运行中的进程"
scriptmate generate "查看网络连接状态"

# Git 操作
scriptmate generate "显示彩色的git状态"
scriptmate generate "创建新分支并切换"

# 网络操作
scriptmate generate "ping google.com 5次"
scriptmate generate "从URL下载文件"
```

## ⚙️ 配置说明

配置文件存储在 `~/.scriptmate/config.json`：

```json
{
    "api_key": "your-api-key",
    "model_name": "gpt-3.5-turbo",
    "base_url": "https://api.openai.com/v1",
    "created_at": "2024-01-01T00:00:00Z"
}
```

## 🔌 支持的大模型服务

ScriptMate 支持所有兼容 OpenAI API 格式的大模型服务：

- **OpenAI**: GPT-3.5、GPT-4、GPT-4 Turbo
- **Azure OpenAI**: 企业级 OpenAI 服务
- **Anthropic Claude**: 通过兼容接口
- **本地模型**: Ollama、LocalAI 等
- **其他服务**: 任何兼容 OpenAI API 的服务

## 🛡️ 安全特性

- **用户确认**: 所有命令执行前都需要用户确认
- **危险命令检测**: 自动识别潜在危险命令
- **安全存储**: API 密钥安全存储，显示时自动掩码
- **预览模式**: 支持预览命令而不执行
- **错误处理**: 完善的错误处理和验证机制

## 🏗️ 技术架构

```
scriptmate/
├── cli.py          # 命令行接口 (Click 框架)
├── config.py       # 配置管理 (JSON 存储)
├── llm_client.py   # 大模型客户端 (OpenAI 兼容 API)
├── executor.py     # 命令执行器 (安全执行)
└── utils.py        # 工具函数
```

## 🧪 开发指南

### 设置开发环境

```bash
git clone https://github.com/your-username/scriptmate.git
cd scriptmate
uv sync --dev
```

### 运行测试

```bash
# 运行所有测试
uv run pytest

# 运行测试并生成覆盖率报告
uv run pytest --cov=scriptmate

# 代码检查
uv run flake8 src/ tests/
uv run black --check src/ tests/
```

### 构建和发布

```bash
# 构建包
uv build

# 发布到 PyPI（需要配置凭据）
uv publish
```

## 📚 项目文档

- **[设计文档](DESIGN.md)**: 详细的架构和设计决策
- **[贡献指南](CONTRIBUTING.md)**: 如何为项目做贡献
- **[更新日志](CHANGELOG.md)**: 版本历史和更新记录
- **[使用示例](examples/)**: 详细的使用示例

## 🤝 参与贡献

我们欢迎贡献！请查看我们的[贡献指南](CONTRIBUTING.md)了解详情。

1. Fork 仓库
2. 创建功能分支
3. 进行更改
4. 添加测试
5. 提交 Pull Request

## 📄 开源许可

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 🆘 获取支持

如果你遇到问题或有建议：

1. 查看 [FAQ](docs/FAQ.md)
2. 搜索现有的 [Issues](https://github.com/your-username/scriptmate/issues)
3. 创建新的 Issue

## 🙏 致谢

- 使用 [Click](https://click.palletsprojects.com/) 构建 CLI 界面
- 使用 [Rich](https://rich.readthedocs.io/) 实现美观的终端输出
- 使用 [uv](https://github.com/astral-sh/uv) 进行快速 Python 包管理

---

**ScriptMate - 你的智能脚本伙伴，让命令行协作如伙伴般默契！** 🚀✨

[中文文档](README_CN.md) | [English](README.md)