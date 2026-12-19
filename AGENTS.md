# AGENTS.md — 软件开发中的哲学原理

## 项目身份

本书从哲学视角审视软件开发，使用 reStructuredText（`.rst`）撰写，基于 Sphinx +
`sphinx_rtd_theme` 构建，目标平台为静态文档站点与 Read the Docs。

- 文档源目录：`source/`
- 构建输出：`_build/html/`（`make html` 后生成，不纳入版本库）
- 目标读者：具备一定开发经验、希望从更高层次理解软件开发的工程师、架构师与技术管理者
- AI 协作规范：本文件；写作与提交约定见 [CONTRIBUTING.md](CONTRIBUTING.md)

## 目录结构

```
软件开发中的哲学原理/
├── source/
│   ├── conf.py                     # Sphinx 配置
│   ├── index.rst                   # 根文档（toctree 入口）
│   ├── preface.rst                 # 前言
│   ├── glossary.rst                # 全书术语表
│   ├── _static/custom.css          # 自定义样式
│   ├── chapter_01_introduction/    # 导论：为什么软件开发需要哲学
│   ├── chapter_02_ontology/        # 软件的本体论
│   ├── chapter_03_complexity/      # 复杂性的哲学
│   ├── chapter_04_abstraction/     # 抽象与形式
│   ├── chapter_05_methodology/     # 方法论
│   ├── chapter_06_dialectics/      # 唯物主义辩证法
│   ├── chapter_07_epistemology/    # 认识论
│   ├── chapter_08_evolution/       # 演化与时间
│   ├── chapter_09_ethics/          # 伦理与社会
│   ├── chapter_10_ai_era/          # 人工智能时代的软件开发
│   ├── chapter_11_conclusion/      # 结语
│   ├── topic_01_rust/              # 专题一：Rust 设计思想
│   ├── topic_02_tensorflow/        # 专题二：TensorFlow 的兴起与没落
│   ├── topic_03_oop_patterns/      # 专题三：面向对象与设计模式
│   └── appendix/                   # 附录（参考书目、术语表入口）
├── scripts/
│   ├── check-rst.sh                # RST 语法检查（Sphinx dummy builder + 内联标记检查）
│   ├── check-cjk-spacing.py        # CJK 与 inline markup 间距检查/自动修复
│   ├── check-links.sh              # 外部链接有效性检查（linkcheck）
│   └── validate-glossary.py        # 术语表覆盖率检查
├── tools/
│   └── check_markdown_width.py     # Markdown 行宽检查（默认 120 显示列）
├── Makefile                        # 统一质量入口（make html / make check / make clean）
├── requirements.txt                # 构建依赖
├── requirements-dev.txt            # 开发工具（sphinx-lint、ruff）
├── pyproject.toml                  # ruff 配置
├── .readthedocs.yaml               # Read the Docs 构建配置
├── .github/workflows/ci.yml        # CI：检查 + 构建 + 定时链接检查
├── .github/workflows/docs.yml      # Docs：构建并部署 GitHub Pages
├── .pre-commit-config.yaml         # pre-commit 钩子配置
├── .editorconfig                   # 编辑器格式约定
├── .gitignore                      # 版本控制忽略规则
├── LICENSE                         # CC BY-SA 4.0
├── README.md                       # 项目说明与快速开始
├── CONTRIBUTING.md                 # 贡献流程与写作检查
├── SECURITY.md                     # 安全问题上报方式
├── CHANGELOG.md                    # 变更日志
└── AGENTS.md                       # 本文件：AI 助手协作规范
```

## 必跑验证命令

修改完成后依次运行，全部通过才算完成：

```bash
make check         # RST 语法 + CJK 间距 + 术语覆盖率 + Markdown 行宽 + sphinx-lint + ruff
python3 -m sphinx -b html -W --keep-going source _build/html  # 警告视为错误
```

工作区导航站点相关命令（在 `/home/gzz/deepbooks` 执行）：

```bash
python3 web/build_all.py --only 软件开发中的哲学原理
python3 web/generate.py --check
```

其他常用命令：

```bash
make html                                  # 构建 HTML
make clean                                 # 清理构建输出
python3 scripts/check-cjk-spacing.py --fix # 自动修复间距问题
pre-commit install                         # 安装提交前钩子
```

## 写作规范

- **案例驱动**：哲学观点必须结合具体项目展开分析，尤其优先选用知名开源项目
  （如 Linux、Git、PostgreSQL、Redis、Kubernetes、LLVM、Rust、PyTorch 等）的源码、
  提交历史、RFC/设计文档或社区事件作为例证，避免只做抽象概念推演
- 案例分析需写清项目与版本（或 commit）、涉及的文件/模块、设计背景、争议点与启示，
  确保读者可追溯、可验证；对无法核实的内容不要当作事实陈述
- 使用简体中文，术语首次出现时附英文原文，如：**软件本体论（Software Ontology）**
- 中英文混排时，中文与 inline markup（`**加粗**`、`` `行内代码` ``、`:role:`）之间必须加空格
- 中文标点使用全角，英文标点使用半角
- 每章遵循“本章概述 → 正文 → 常见陷阱 → 本章小结”的结构
- 每章以 `.. todo::` 标记尚未完成的段落，完成后删除
- 提示、注意事项、警告分别使用 `.. tip::`、`.. note::`、`.. warning::`
- 图表优先使用 Mermaid 内嵌在 RST 中
- 内部引用使用 `:ref:` 或 `:doc:`；文件路径使用相对于项目根目录的路径
- Markdown 文档单行显示宽度不超过 120 列（CJK 字符按 2 列计）

## 术语规范

- 术语定义统一维护在 `source/glossary.rst`（`.. glossary::` directive）
- 正文中**加粗文本保留给术语使用**，与术语表做双向校验
- 新增术语后运行 `python3 scripts/validate-glossary.py`，确保正文与术语表互相覆盖

## 协作边界与红线

- **禁止**写入密钥、真实 token、个人凭据或本机绝对路径
- **禁止**手工编辑 `_site/` 与 `web/index.html` 等生成产物
- **禁止**绕过 CI 检查或提交未通过 `make check` 的改动
- 修改 `source/conf.py`、主题、CI 流程、章节顺序或目录结构前，先向维护者说明并确认
- 新增或重命名章节时，同步更新 `source/index.rst`、本书 `AGENTS.md` 与 `README.md`
- 不直接向 `main` 分支推送未经审查的改动；先建分支并自检
- 文档需通过 <http://127.0.0.1:18888/> 访问，`file://` 下 Mermaid 与 MathJax 会加载失败

## 常见问题

1. **RST 加粗与中文紧邻**：`**术语**` 与中文之间缺少空格会导致标记失效，先跑
   `python3 scripts/check-cjk-spacing.py --fix`
2. **glossary 缺少标题**：`glossary.rst` 必须包含 RST 标题，否则 Sphinx 报 `toc.no_title` 警告
3. **空 toctree 条目**：新增章节时同步在 `source/index.rst` 登记，避免 `toc.not_included` 警告
4. **Markdown 超宽**：长句手动换行，不要为绕过检查改写表格或代码块结构
