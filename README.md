# Nero 的札记

个人博客：https://n1ro02.github.io/

使用 GitHub Pages 的 `n1ro02.github.io` 同名站点仓库。纯静态页面，无需安装前端依赖。

## 写文章

1. 编辑 `content/posts.json`，添加一项：`title`、`date`（YYYY-MM-DD）、`category`、`url`（如 `/2026/11/18/hello/`）、`body`（HTML 正文）、`excerpt`（摘要）、`search`（用于全文搜索的纯文本）。保持每个 URL 唯一，正文仅使用可信 HTML。
2. 执行 `python scripts/build.py`。
3. 将生成的页面和源内容一起提交至 `main`。

原有三篇文章与 URL 已保留。历史文章正文来自原仓库；Python 原先无标题，现显示为“Python 基础：数据结构与推导式”。

## 发布

仓库 Settings → Pages：选择 Deploy from a branch，`main` 分支，`/ (root)`。之后提交会触发更新。

功能：响应式布局、全文搜索、分类筛选、时间归档、深浅色切换、本地主题记忆、RSS、站点地图、404 页面。

样式位于 `assets/blog.css`，交互位于 `assets/blog.js`，页面模板位于 `scripts/build.py`。
