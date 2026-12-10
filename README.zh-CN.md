<p align="right">
  <a href="./README.md">English</a> · <strong>简体中文</strong>
</p>

<p align="center">
  <img src="./assets/readme/hero.svg" width="100%" alt="vint-readme-design：以用户价值与真实效果前置的 GitHub README 设计 Skill">
</p>

<p align="center">
  <a href="./SKILL.md"><img src="https://img.shields.io/badge/Agent_Skill-vint--readme--design-2563EB?style=flat-square" alt="Agent Skill vint-readme-design"></a>
  <img src="https://img.shields.io/badge/python-%3E%3D3.10-16A34A?style=flat-square" alt="Python 3.10+">
  <a href="./LICENSE"><img src="https://img.shields.io/badge/license-MIT-0F172A?style=flat-square" alt="MIT License"></a>
</p>

把偏重内部架构的 GitHub README 改造成**用户优先的转化漏斗**——先讲清项目能做什么、展示真实效果证据（界面截图、终端输出或作品画廊）与人话版核心功能，再按需补充架构文档——并附带零依赖 Python 脚本做确定性交付校验。

## 效果预览

<p align="center">
  <img src="./assets/readme/before-after.svg" width="100%" alt="改造前后对比：从内部架构术语堆砌到用户价值前置、真实效果展示与脚本自动校验">
</p>

<p align="center">
  <img src="./assets/readme/workflow.svg" width="100%" alt="四步执行流程：仓库分类与用户简报、重构转化漏斗、真实截图与 vint-draw 配图分工、确定性脚本验收">
</p>

## 核心功能

- **用户优先转化漏斗**：用清晰的阅读顺序替代内部架构备忘录——*做什么 → 真实效果预览 → 核心功能 → 快速开始 → 可选架构文档*。
- **按仓库类型分流证据**：**GUI 应用**优先真实界面截图 / GIF；**CLI 工具**优先真实命令与输出；**Agent Skill** 优先作品画廊 / 前后对比；**库与 SDK** 优先 5 行可复制代码。
- **截图与 SVG 明确分工**：绝不用架构图冒充产品界面截图；Hero Banner 与概念配图统一委托给 [`$vint-draw`](https://github.com/VintLin/vint-draw) 作为视觉单一事实源。
- **确定性本地审计**：零依赖 Python 3 脚本自动检查断链、缺失资源、`alt` 文本、SVG 明暗画布安全、隐私路径泄漏及用户优先结构顺序。

| 模式 | 修改范围 | 默认不动的内容 |
| :--- | :--- | :--- |
| **README 模式** | 套用用户优先双语骨架（`README.md` + `README.zh-CN.md`）、真实证据排布、状态徽章、Star History 与 `assets/readme/*` | 未获授权不提交、不推送、不发 PR |
| **仅配图模式** | 只规划并产出指定的 `assets/readme/` 视觉资源 | 不改动现有 `README.md` 文案与链接 |
| **只读审计模式** | 输出阅读顺序、UI 截图缺失、断链、Alt 缺失、SVG 安全与隐私泄漏检查报告 | 不修改仓库内任何文件 |

## 快速开始

使用命令行安装，或直接将 `https://github.com/VintLin/vint-readme-design` 发给 Agent 安装：

```bash
npx skills add VintLin/vint-readme-design
```

调用示例：

```text
用 $vint-readme-design 重构当前仓库的 README，突出用户功能与真实界面/输出效果，先做本地校验不要推送。
```

```text
用 $vint-readme-design 的仅配图模式（结合 $vint-draw）为当前仓库绘制一张 Hero SVG，不改动 README.md。
```

```text
用 $vint-readme-design 只读审计当前仓库的 README.md 和 README.zh-CN.md。
```

## 架构与文档

- 所有 SVG 视觉 Token、明暗主题 CSS 变量（`--canvas`、`--ink`、`--accent`）、字体规范与 Chrome 严格校验（`verify-svg.mjs --strict`）均以 [`vint-draw`](https://github.com/VintLin/vint-draw) 为唯一事实源。
- 零外部依赖；`python3 scripts/audit_readme.py README.md [README.zh-CN.md ...]` 仅依赖 Python 3.10+ 标准库。
- 绝不虚构 Star 数、性能基准或用户背书；默认拦截本机绝对路径与敏感凭据进入公开文件。
- 完整规则与参考：[`SKILL.md`](./SKILL.md) · [`references/content-architecture.md`](./references/content-architecture.md) · [`references/visual-system.md`](./references/visual-system.md) · [`references/github-svg-rules.md`](./references/github-svg-rules.md)。

## Star History

<a href="https://www.star-history.com/#VintLin/vint-readme-design&Date">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=VintLin/vint-readme-design&type=Date&theme=dark" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=VintLin/vint-readme-design&type=Date" />
   <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=VintLin/vint-readme-design&type=Date" />
 </picture>
</a>

## 开源协议

[MIT](./LICENSE)
