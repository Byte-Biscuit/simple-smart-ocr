# Simple Smart OCR

简体中文 | [English](README.md)

一个功能强大、易于使用的 OCR 和二维码识别桌面应用，基于 Python 和 PySide6 构建。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.12+-blue.svg)](https://www.python.org/downloads/)
[![PySide6](https://img.shields.io/badge/PySide6-6.0+-green.svg)](https://pypi.org/project/PySide6/)
[![uv](https://img.shields.io/badge/uv-Managed-blue.svg)](https://github.com/astral-sh/uv)

## 📸 应用界面

![应用主界面](images/screenshot-zh-1.png)

---

## 💡 项目背景

在日常工作中，经常需要对截图进行文字识别。起初尝试了以下本地化方案：

-   **PaddleOCR 本地部署**：百度飞桨的 OCR 模型
-   **Hugging Face 模型**：下载优秀的开源 OCR 模型本地运行

然而在实际应用中发现：

-   ⚠️ **资源占用高**：模型运行需要大量内存和计算资源
-   ⚠️ **安装包体积大**：包含模型文件后应用体积达数百 MB 甚至 GB
-   ⚠️ **使用门槛高**：普通用户需要配置 CUDA、下载模型等复杂操作

为了让工具更易用、更轻量，最终选择了 **API 驱动方案**：

-   ✅ **轻量级**：应用体积小，无需下载大型模型文件
-   ✅ **零配置**：普通用户只需填写 API Key 即可使用
-   ✅ **高性能**：利用云端算力，识别速度快且准确
-   ✅ **免费额度**：百度云每月 1000 次、Google Gemini 每分钟 60 次免费调用

> 本项目专注于提供简单易用的 OCR 工具，而非本地模型推理方案。如果您需要完全离线的 OCR 能力，推荐使用 PaddleOCR。

---

## 🎯 快速了解

```mermaid
graph LR
    A[图片输入] --> B{选择识别方式}
    B -->|OCR文字识别| C[选择引擎]
    B -->|二维码识别| D[离线解码器]

    C --> E[百度云 OCR API]
    C --> F[Google Gemini LLM]
    C --> G[其他 LLM]

    E --> H[识别结果]
    F --> H
    G --> H
    D --> H

    H --> I[自动复制到剪贴板]

    style A fill:#e1f5ff
    style H fill:#c8e6c9
    style I fill:#fff9c4
```

## ✨ 如何使用

### 下载即用

1. 访问 [Releases 页面](https://github.com/Byte-Biscuit/simple-smart-ocr/releases)
2. 下载最新版本压缩包（`simple-smart-ocr-vX.X.X.zip`）
3. 解压后运行 `SimpleSmartOCR.exe`

> 💡 **提示**：二维码识别功能无需配置，开箱即用！

---

### 配置 API Key（使用 OCR 功能必需）

```mermaid
flowchart LR
    A[开始] --> B{选择引擎}

    B -->|百度云 OCR| C[fa:fa-cloud 申请百度 API]
    B -->|Google Gemini| D[fa:fa-brain 申请 Gemini API]

    C --> E[每月 1000 次免费额度]
    D --> F[每分钟 60 次免费调用]

    E --> G[填入软件设置]
    F --> G

    G --> H[fa:fa-check 开始识别]

    style A fill:#e3f2fd
    style E fill:#c8e6c9
    style F fill:#c8e6c9
    style H fill:#fff9c4
```

---

## 📂 目录监控功能

### 功能说明

点击 `选择图片目录` 后，应用会自动监控该目录的文件变化：

-   **文件列表**：目录下的图片文件按创建日期倒序排列（最新的在最上面）
-   **图片预览**：单击或双击图片，在右侧预览区域查看；点击预览图可放大
-   **执行识别**：双击选中图片后，点击对应的识别按钮
    -   `文字识别`：提取图片中的文字内容
    -   `二维码识别`：解码图片中的二维码信息
-   **自动监控**：新增图片到目录后，自动出现在文件列表中

---

## 🤝 贡献指南

欢迎社区贡献！你可以通过以下方式参与：

-   🐛 提交 Bug 报告
-   💡 提出新功能建议
-   🔧 提交代码改进
-   📖 完善文档
-   🌍 添加新语言翻译
-   ⭐ Star 项目表示支持

## 📄 开源协议

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件。
