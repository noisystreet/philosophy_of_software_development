# 更新日志

本项目的所有重要变更均记录在此文件中。

格式参考 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)。

## [Unreleased]

### Added

- 新增专题一：Rust 设计思想，结合 Rust 1.100 标准库源码、参考手册与 Cargo、RustSec、cargo-vet
  等生态工具，分析所有权与借用、零成本抽象、类型状态、safe/unsafe 边界、编译器诊断、edition
  演化与供应链治理中的哲学原理
- 新增专题二：TensorFlow 的兴起与没落，结合 TensorFlow 官方仓库完整提交历史、源码、发布说明
  与 Keras 3、PyTorch、LiteRT 等生态材料，分析数据流图本体论、立即执行与 ``tf.function`` 的
  扬弃、平台复杂性与路径依赖，以及框架兴衰中的社会认识论与开源治理问题
- 新增专题三：面向对象与设计模式，梳理 Simula、CLU、Smalltalk 与 GoF 模式目录的思想源流，
  说明经典模式的来龙去脉、代价与语言演化带来的消解，并从对象本体论、抽象与复杂性、辩证法、
  社会认识论和路径依赖等角度展开分析
- 完善薄弱章节：第十一章补第十章回顾、智能体线索与开放问题；第二章补本体论立场、类型/个例
  与模型权重层次；第三章补 *Out of the Tar Pit* 与必要多样性；第五章补范式、研究纲领、设计科学
  与指标异化；第七章补观察的理论负载与社会认识论；第八章补 Kubernetes 废弃政策与 RFC 8996；
  第九章补 xz 伦理推演与治理机制
- 第十章新增“Harness 工程”相关章节：结合 SWE-agent、OpenHands、Anthropic 长时运行实践
  与 harness 演化对照研究，分析接口、沙箱、上下文和反馈回路背后的本体论、认识论、方法论与伦理问题
- 编写第十一章正文：以 The Stack、StarCoder、SWE-bench、Copilot 安全性研究与 curl 贡献指南讨论人工智能时代的软件开发
- 编写第十章结语：回顾全书主线，总结哲学的能力边界与开放问题
- 编写第九章正文：以技术中立论、隐私与安全、开源协作、xz 后门与人工智能责任讨论技术伦理
- 编写第八章正文：以技术债务、Git 哈希迁移、Hyrum 定律、Rust edition 与渐进迁移模式讨论演化与时间
- 编写第七章正文：以 xz 后门调查、Git 工具、PEP 文档、可观察性与事后复盘讨论认识论、心智模型与组织知识
- 编写第六章正文：以 Log4j、Python 2 到 3 迁移、CAP 权衡、etcd 空间配额、Linux BKL 与 Rust 所有权讨论唯物主义辩证法
- 编写第五章正文：以 Git、PostgreSQL、Rust、敏捷宣言与 IETF 共识实践讨论科学方法、工程设计、有限理性与实践智慧
- 编写第四章正文：以关系模型、Unix 文件描述符、Rust/Python 类型机制、seL4 与 CompCert 讨论抽象与形式化
- 编写第三章正文：以 Brooks、Parnas、Linux 内核、PostgreSQL 与 SQLite 为例讨论本质/偶然复杂性与软件熵
- 编写第二章正文：从语法与语义、形式与质料、程序与进程的同一性讨论软件本体论
- 编写第一章正文：以 GitLab 故障、Heartbleed 与 PostgreSQL 隔离级别为例介绍概念分析
- 搭建 Sphinx 书籍项目骨架：前言、十章占位、附录与术语表
- 新增唯物主义辩证法章节，并顺延后续章节编号
- 新增 README、AGENTS、CONTRIBUTING、SECURITY 等协作文档
- 新增 RST 语法、CJK 间距、术语覆盖率、Markdown 行宽与链接检查脚本
- 新增 CI、pre-commit、EditorConfig 与统一 `make check` 入口

### Changed

- 统一章节编号：人工智能时代与结语章节目录改为 `chapter_10_ai_era`、`chapter_11_conclusion`，并同步修正正文引用
- 补写前言正文（写作动机、全书结构、阅读路线、写作约定与致谢）
- 补写参考书目，按哲学与科学哲学、技术哲学与伦理学、软件工程经典、项目文档与标准分类整理
- 统一 CI 与 pre-commit 的检查入口，并启用 sphinx-lint 与 ruff
- 明确写作规范：内容需结合具体项目（尤其是开源项目）的源码、历史与设计案例展开分析
- 项目更名为《软件开发中的哲学原理》

- 新增 GitHub Pages 部署工作流与在线阅读地址

### Fixed

- 修复 `check-rst.sh` 吞掉 Sphinx 报错退出码的问题

### Removed
