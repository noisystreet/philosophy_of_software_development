# 更新日志

本项目的所有重要变更均记录在此文件中。

格式参考 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)。

## [Unreleased]

### Added

- 搭建 Sphinx 书籍项目骨架：前言、十章占位、附录与术语表
- 新增唯物主义辩证法章节，并顺延后续章节编号
- 新增 README、AGENTS、CONTRIBUTING、SECURITY 等协作文档
- 新增 RST 语法、CJK 间距、术语覆盖率、Markdown 行宽与链接检查脚本
- 新增 CI、pre-commit、EditorConfig 与统一 `make check` 入口

### Changed

- 统一 CI 与 pre-commit 的检查入口，并启用 sphinx-lint 与 ruff

### Fixed

- 修复 `check-rst.sh` 吞掉 Sphinx 报错退出码的问题

### Removed
