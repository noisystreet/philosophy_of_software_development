# 软件开发中的哲学原理

以哲学视角审视软件开发：软件的本质、复杂性与抽象、方法论与辩证法、认识论、演化与伦理。

目标读者：具备一定开发经验、希望从更高层次理解软件开发的工程师、架构师与技术管理者。

在线阅读：<https://noisystreet.github.io/philosophy_of_software_development/>

## 目录结构

```
source/
├── index.rst                    # 根文档
├── preface.rst                  # 前言
├── glossary.rst                 # 术语表
├── chapter_01_introduction/     # 导论：为什么软件开发需要哲学
├── chapter_02_ontology/         # 软件的本体论
├── chapter_03_complexity/       # 复杂性的哲学
├── chapter_04_abstraction/      # 抽象与形式
├── chapter_05_methodology/      # 方法论
├── chapter_06_dialectics/       # 唯物主义辩证法
├── chapter_07_epistemology/     # 认识论
├── chapter_08_evolution/        # 演化与时间
├── chapter_09_ethics/           # 伦理与社会
├── chapter_10_ai_era/           # 人工智能时代的软件开发
├── chapter_11_conclusion/       # 结语
├── topic_01_rust/               # 专题一：Rust 设计思想
├── topic_02_tensorflow/         # 专题二：TensorFlow 的兴起与没落
├── topic_03_oop_patterns/       # 专题三：面向对象与设计模式
└── appendix/                    # 附录（参考书目、术语表入口）

scripts/                         # RST / CJK 间距 / 术语 / 链接检查脚本
tools/                           # Markdown 行宽检查脚本
```

## 本地构建

```bash
python3 -m pip install -r requirements-dev.txt
make html          # 构建 HTML
make serve         # 构建并在 localhost:8000 启动预览
make check         # RST 语法 + CJK 间距 + 术语覆盖率 + Markdown 行宽 + lint
```

可选安装 pre-commit 钩子：`pre-commit install`。

协作规范与写作约定见 [AGENTS.md](AGENTS.md)，贡献流程见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 许可证

[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
