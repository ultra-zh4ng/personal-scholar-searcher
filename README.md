# personal-scholar-searcher
An ai agent for personal rearcher from university, to save your time on dairy paper searching.
# 📚 Academic Agent: 个人学术智能助理

> 基于长链推理的智能论文筛选与深度阅读 Agent | Daily Paper Assistant

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![LLM](https://img.shields.io/badge/LLM-OpenAI%2FOllama-green)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

## 🎯 项目简介

**Academic Agent** 是一个基于 LLM 长链推理的科研论文智能助理。它能每天自动从 arXiv ／ Google Scholar 检索指定领域的论文，通过 **AI 相关性评估 → 高分论文 PDF 自动下载 → 深度长篇阅读笔记生成** 的完整流水线，帮助科研人员从海量论文中快速筛选出高质量的文献，并自动产出包含批判性思考的每日简报。

> 🧠 本项目的核心设计初衷是解决 **「论文信息过载」** 与 **「筛选的认知疲劳」** 痛点，该 Agent 能够：
> - 每天自动关注您的研究方向最新成果
> - 用 AI 预判相关性（避免浪费时间阅读无关论文）
> - 对高价值论文自动生成 **深度理解报告**（甚至包含优缺点分析）

---

## 🚀 核心功能与架构

### 🔍 智能工作流（长链推理）

```mermaid
graph TD
    A[规划：配置关键词] --> B[检索：arXiv 抓取元数据]
    B --> C{AI 相关性评估}
    C -->|分数 < 7| D[仅记录标题]
    C -->|分数 ≥ 7| E[下载 PDF]
    E --> F[长文深度分析]
    F --> G[生成每日简报 MD]
    D --> G