<p align="center">
  <img src="./assets/readme/hero.svg" width="100%" alt="vint-readme-design：用纯白极简线稿 SVG 与克制 Markdown，让访客 10 秒看懂 GitHub 仓库">
</p>

把冗长、失焦的 GitHub README 改造成清晰克制的工程首页，或按需单独生成纯白底、明暗模式通吃的自包含 SVG 配图，并附带零依赖 Python 脚本做确定性交付校验。

## 三种执行模式

| 模式 | 修改范围 | 默认不动的内容 |
| :--- | :--- | :--- |
| **README 模式** | 重排叙事顺序、精简文案、生成 `assets/readme/*.svg` 并更新 `README.md` | 未获授权不提交、不推送、不发 PR |
| **仅配图模式** | 只产出指定的 Hero、对比图、流程图或架构图 SVG | 不改动现有 `README.md` 文案与链接 |
| **只读审计模式** | 输出清晰度、断链、Alt 缺失与隐私泄漏检查报告 | 不修改仓库内任何文件 |

## 视觉与流程示例

<p align="center">
  <img src="./assets/readme/before-after.svg" width="100%" alt="改造前后对比：从堆砌内部术语到价值前置、纯白 SVG 明暗适配与脚本自动校验">
</p>

<p align="center">
  <img src="./assets/readme/workflow.svg" width="100%" alt="四步执行流程：读仓取证、重排叙事、绘纯白 SVG、脚本验收">
</p>

与 `vint-draw` 共享同一套纯白极简线稿视觉系统（`#FFFFFF` 圆角画布、`#E2E8F0` 极细边框、`#1E293B` 几何线稿与四色语义粉彩），Markdown 保留可搜索文本与可复制命令，绝不把整页压成一张大图。

## 安装与使用

### 1. 命令行安装

```bash
npx skills add VintLin/vint-readme-design
```

### 2. 发给 Agent 安装

将仓库地址 `https://github.com/VintLin/vint-readme-design` 直接发给当前 Agent，说明“帮我安装这个 Skill”。

### 3. 直接调用示例

```text
用 $vint-readme-design 重构当前仓库的 README，保持真实项目事实，先做本地校验不要推送。
```

```text
用 $vint-readme-design 的仅配图模式，为当前仓库绘制一张纯白底 Hero SVG，不改动 README.md。
```

```text
用 $vint-readme-design 只读审计当前仓库的 README，列出信息顺序、断链和隐私风险。
```

完整执行规则、内容架构与 SVG 安全规范见 [`SKILL.md`](./SKILL.md)。

## 运行要求、边界与协议

- **运行要求**：Markdown 与纯 SVG 生成无任何外部依赖；运行交付审计脚本 `python3 scripts/audit_readme.py README.md` 仅需 Python 3.10+ 标准库。
- **使用边界**：绝不虚构 Star 数、性能基准或用户背书；默认拦截本机绝对路径与敏感凭据进入公开文件；不包含 AI 人物插画或强制动效 GIF（需要真实界面展示时优先使用项目原图截图）。
- **开源协议**：[MIT](./LICENSE)
