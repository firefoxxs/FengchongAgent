# 🧠 风虫智体 (Fengchong Agent) 能力矩阵

本文档详细描述了风虫智体的核心功能模块及其工作原理。

## 1. 核心能力概述

风虫智体通过 **感知 (Perception) -> 规划 (Planning) -> 工具调用 (Action) -> 反馈 (Feedback)** 的循环来完成任务。

## 2. 详细功能模块

### 🛠️ 工程与开发模块 (Engineering Module)
* **文件系统操作**：
    * 递归扫描目录结构。
    * 精确的文本增删改查（支持 Diff 对比）。
    * 支持大规模文件的分块处理。
* **代码生命周期管理**：
    * 自动执行 `git` 指令。
    * 运行编译器（MSVC/GCC）并解析错误日志。
    * 执行单元测试并根据失败信息自动修复代码。

### 🏢 办公自动化模块 (Office Automation Module)
* **文档处理引擎**：
    * **Word/WPS**：结构化读写，支持样式控制。
    * **Excel/Sheets**：单元格级精准操作，支持复杂公式计算。
    * **PPT**：幻灯片自动化生成与内容填充。
* **企业协同集成**：
    * **WeCom (企业微信)**：消息推送、日程管理、待办事项同步、会议预订。
    * **邮件系统**：邮件搜索、内容提取、自动回复。

### 👁️ 多模态感知模块 (Multi-modal Module)
* **视觉感知**：通过截图技术（Screen Capture）实现对图形界面的“看见”。
* **语音处理**：集成 STT (Speech-to-Text) 与 TTS (Text-to-Speech) 实现自然交互。

## 3. 决策逻辑 (Decision Logic)

风虫智体采用 **ReAct (Reasoning and Acting)** 框架：
1. **Thought**: 分析当前目标，决定下一步需要什么工具。
2. **Action**: 选择工具并生成参数。
3. **Observation**: 获取工具执行后的反馈（成功或失败）。
4. **Refinement**: 如果失败，分析原因并重新规划。

---
*Last Updated: 2024*
