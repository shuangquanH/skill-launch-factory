# 上架变现工厂（Skill Launch Factory）

一个 WorkBuddy 专家团，把「技能文件 / Agent 项目 / 一个想法」加工成可上架变现的 skill 或专家团，落到 Git 仓库中持续维护。

**本工厂不负责上架或上传。** 流程到「产出最终产物并提交到 Git 仓库」为止；上架动作由用户在客户端自行完成，工厂不提示任何上传入口或官方 API。

**能力边界（必读）**：本工厂是**同形态改造流水线**——把已有 skill 改造成新 skill、把已有专家团改造成新专家团，或从想法从零生成单一形态产物。**不支持跨形态转换**（skill↔专家团互相转换），**不接受网站 URL 作为输入**（无网页抓取工艺）。详见「一、它能做什么」。

## 一、它能做什么

按主理人编排的七阶段流水线运行：

| 阶段 | 角色 | 产出 |
|---|---|---|
| Phase 0 输入解析、命名与形态判定 | 主理人 | 判定 A/B 类输入、产物形态（skill / 专家团二选一）、自动起一个合法的新名字，并确定归档名后缀（skill → `-skill`，专家团 → `-team`） |
| Phase 0.5 项目精简 | 项目架构师 | A 类精简副本（保留全部许可文件），B 类跳过 |
| Phase 1 合规审查 + 建仓 | 合规审查员 / 主理人 | 能否上架的结论 + 依据 + 风险提示；通过后立即建 public 仓库并 clone 到 `output/<归档名>/` |
| Phase 2 架构与优化 | 项目架构师 | 优化后的产物（高效率、低占用、省 token），提交 Git |
| Phase 3 全量改名 | 改名工程师 | 项目名与代码标识符全量改成新名字，提交 Git |
| Phase 4 依赖迁移 | 依赖工程师 | 外部依赖下载、解包、改名、打包、上传 git、改写依赖地址，提交 Git |
| Phase 5 产物校验与交付 | 打包工程师 / 主理人 | 结构校验结论 + 最终 Git 提交；确认本地与远端干净完整 |

**A 类输入**：技能文件、Agent 项目（有现成资产可改造）—— 走精简、优化、改名、依赖迁移。
**B 类输入**：一个想法（无现成资产）—— 走需求澄清、结构设计、从零生成。
**不支持的输入**：网站 URL。本工厂无网页抓取/镜像工艺，无法把 URL 落地为本地文件；请在输入前自行保存为本地技能文件或项目目录。

**产物形态**：每次运行只产一种，skill 或专家团。用户明确指定则按指定；未指定则主理人提示选择并结合输入给出建议。专家团内部的 `skills/<name>/` 属于该专家团的一部分，不算第二份产物。

**同形态约束**：产物形态应与输入形态一致——skill 文件生成 skill、专家团包生成专家团、想法按用户指定生成单一形态。**不支持跨形态转换**（skill→专家团或专家团→skill）：两类产物的目录结构、必需文件（skill 的 SKILL.md vs 专家团的 plugin.json/头像）完全不同，流水线无转换工艺。若确需跨形态，请人工重组后再作为 A 类输入。

## 二、固定配置

| 项 | 值 |
|---|---|
| 团队标识 | `skill-launch-factory` |
| 知识库 | `知识库/`（相对专家团包根，用 `Glob(pattern: "**/知识库/0*.md")` 发现实际路径，不假设工作空间层级；9 个主题文件 + 1 个总索引 + docs_raw 底稿目录） |
| 依赖仓库 | `https://github.com/shuangquanH/private-skill-sdk`（SSH 已配，须设为公开） |
| 产物仓库 | Phase 1 通过后新建的 public 仓库 `https://github.com/shuangquanH/<新名字>`（仓库名无后缀）；本地 clone 到 `output/<归档名>/`，归档名 = `<新名字>-skill` 或 `<新名字>-team` |
| 运行期报告 | **不生成任何报告文件**；所有专业结论以消息回传主理人 |

## 三、目录结构

```text
上架变现专家团/
├── .codebuddy-plugin/plugin.json
├── fengling-logo.png               # 统一品牌 logo（512×512），所有产物的团队头像/skill logo 来源
├── avatars/                        # 7 张 512×512 头像（工厂自身；成员占位图）
├── agents/                         # 6 个角色定义
│   ├── skill-launch-factory-team-lead.md
│   ├── compliance-checker.md
│   ├── project-architect.md
│   ├── rename-engineer.md
│   ├── dependency-engineer.md
│   └── package-builder.md
├── setting.json                    # 单数，官方模板口径
├── settings.json                   # 复数，双文件兜底
├── risk-playbook.md                # 风险处置手册（随包分发）
├── spec-checklist.md               # 产物硬规则校验清单（工厂包根目录文件，仅工厂内部使用，不进入产物包；唯一权威口径）
├── 知识库/                         # 本机知识库：9 个主题文件 + 总索引 + docs_raw 底稿
├── README.md
├── output/<归档名>/                # 唯一产物仓库：clone 的 Git 仓库，目录名带 -skill / -team 后缀
├── output/<归档名>.zip            # 仅正式交付时生成，与产物仓库同级（调试阶段无）
├── working-space/                  # 工厂工作区：精简副本、改名与依赖处理副本
├── product-test-space/             # 产物测试：冒烟测试、用例实测
├── reference-materials/            # 制作 skill / 专家团的参考资料、外部仓库克隆
├── test-scripts/                   # 调试类、临时类脚本（不进入产物仓库）
└── checks/                         # 产物硬规则校验脚本（含 F 节中文化校验，仅工厂内部使用，不进入产物包）
```

`output/` 中**只允许存在产物仓库**；过程材料一律放根目录的四个专用目录。产物目录与正式 zip 一律使用带形态后缀的归档名（`-skill` / `-team`），zip 内根目录名必须与归档目录名一致，见 `spec-checklist.md` A16。

## 四、怎么用

1. 在 WorkBuddy 客户端导入本专家团（或先把本目录压缩成 zip 后创建专家团）。
2. 用 quickPrompts 之一发起任务，说明输入来源：本地技能文件/Agent 项目路径，或一个想法（不接受网站 URL）。
3. 主理人会在 Phase 0 与你确认输入类型、产物形态（skill / 专家团）和新名字。
4. 合规通过后，主理人立即在 GitHub 建 public 仓库并 clone 到 `output/<归档名>/`；此后每次修改都会 commit + push。**凭证**：建仓优先用 `gh` CLI 登录态（`gh repo create <新名字> --public --confirm`），备选环境变量 `GITHUB_TOKEN` 走 REST API；clone / push 一律走本机已配的 SSH key（`git@github.com:...`），不依赖 HTTPS token。凭证只在本机使用，绝不写入产物。clone 命令固定为 `cd output && git clone git@github.com:shuangquanH/<新名字>.git <归档名>`（显式传带后缀的目标目录名），结果直接是 `output/<归档名>/`，不要先 mkdir 再 cd 进去 clone，否则会嵌套成 `output/<归档名>/<归档名>/`。
5. 若合规审查不通过，流程在 Phase 1 终止并给出原因，不建仓。
6. 流程结束时，`output/<归档名>/` 与远端仓库都是干净完整的最终产物。

## 五、规则更新（2026-12-03）

- **Git 持续同步**：合规通过后立即建 public 仓库并 clone 到 `output/<归档名>/`，每次新增 / 修改即时 commit + push，最终本地与远端均 clean。
- **一次只产一种**：skill 或专家团二选一；未指定时先提示用户选择并给出建议。
- **不生成报告文件**：运行过程的所有专业结论以消息回传，不落盘 Markdown 报告。
- **目录重构**：`working-space/`（工厂工作）、`product-test-space/`（产物测试）、`reference-materials/`（制作资料）、`test-scripts/`（调试脚本），`output/` 只放产物。
- Phase 0.5 精简**不删除 LICENSE 及许可相关文件**，必须保留，以符合开源许可证与开发者公约 2.7.1。
- 合规审查发现风险时区分【不可整改/致命】与【可整改】：可整改风险由主理人调度成员整改并复审，最多 3 轮；只有不可整改风险才终止。
- 风险成功解决后，主理人把方案写入包内 `risk-playbook.md`，后续运行优先复用已验证方案。
- **发布失败/驳回后重传必须递增版本**：首次提交 `1.0.0`，此后每次失败重试按 patch 位 +1（如 `1.0.1`），并在产物根 `版本说明.md` 简要记录本次修改或新增内容；版本说明不得抄写被判违规的原文（如鉴权命令字面量），只写泛化描述，避免重传再次命中敏感词。
- **权威校验清单 `spec-checklist.md`（工厂包根目录文件，仅工厂内部使用，不进入产物包）**：把知识库规则 + 平台实测汇总成一张可机器执行的清单（A 通用 / B 专家团 / C skill / D 发布剔除 / E 专家团行为规则 / F 中文化校验）。项目架构师与打包工程师在 Phase 2/5 落盘后**必须实际 Read 它、逐项跑命令贴输出**，禁止凭记忆或目测判 PASS。这解决"合规审查员读知识库做判断、但写文件的人不读规则"的传递衰减。
- **中文化必校验（用户规则 2026-12-07 新增）**：README、SKILL.md 正文、agents、references、risk-playbook、版本说明必须中文；.py/.js/.mjs/.ts/.sh 的注释必须中文。LICENSE 原文、plugin.json 英文字段、SKILL.md frontmatter 的 `*_en` 字段必须保留英文，不得为通过校验而翻译。打包前运行 `python checks/localization_check.py <产物>`（F 节），退出码 0 方可提交。
- **实测优先**：知识库【未写明】/【推断】与官方模板包或平台实测冲突时以实测为准（如 `setting.json`+`agent` 字段、汉字数口径、版本递增），并把结论回填知识库主题文件 + `spec-checklist.md`。知识库本身有缺口，"认真读知识库"不足以规避所有错误。
- **一律剔除发布功能**：生成或改造 skill/专家团时，无论来源项目是否自带，发布/画廊/图库/上传功能一律删除并清除相关文字（见 `spec-checklist.md` D 节）。
- **上传包 ≤ 20MB（实测新增）**：平台对 skill 与专家团上传包都有 20MB 硬上限，超限直接拒绝。打包工程师必须在 Phase 5 校验体积（spec-checklist A15）；素材密集的产物用图片重编码（长边 1400px、JPEG/WebP 有损、PNG optimize，文件名不变）压到 20MB 以下。专家团豁免目录层级限制（A14），但不豁免体积限制。
- **归档名带形态后缀（2026-12-08 用户规则）**：`output/` 下的产物目录与正式 zip 命名为 `<新名字>-skill`（skill）或 `<新名字>-team`（专家团）；原名已带对应后缀时不重复追加。后缀只用于本地归档分类，不进入 `plugin.json.name`、SKILL frontmatter `name` 与 GitHub 仓库名。校验见 `spec-checklist.md` A16。
- **专家团行为规则必校验（实测新增）**：静态结构合规不等于运行时合格。打包前必须按 spec-checklist E 节校验简报硬约束清单、体量上限、调度门禁、阶段串行、审计轮次、非代码路径、参考文件完整读取、增量实现（E1–E8）。
- **凭证扫描用严格模式（实测新增）**：`sk-[a-zA-Z0-9]{20,}` 等长密钥体正则，避免宽模式误伤 `flask-conical`/`metamask-icon`/`sk-hynix` 等技术名词（spec-checklist A5）。

## 六、已知限制与风险

1. **知识库为工厂包内相对路径**：知识库位于 `知识库/`（相对专家团包根，用递归 Glob 发现，不硬编码包名前缀、不假设工作空间层级），仅在工厂包完整时有效；只分发产物包时合规审查员读不到知识库，Phase 1 失效。本专家团适合本机自用。
2. **依赖仓库必须公开**：私有仓库会导致成品在云端运行时无法拉取依赖。依赖工程师是可见性的**责任角色**（手册第 3.3 节）：push 前检查，发现 Private 时先经主理人取得用户知情同意，再执行 `gh repo edit shuangquanH/private-skill-sdk --visibility public --accept-visibility-change-consequences` 并复核；用户拒绝则记为未处理项、不得继续 push。主理人 Phase 4 设可见性门禁。
3. **产物仓库为 public**：Phase 1 通过后自动新建公开仓库，产物源码对所有人可见。
4. **主理人设置文件（已实测修正）**：官方模板包 `trading-team.zip` 使用 `setting.json`（单数）+ `{"agent": "<主理人名>"}`；官方文档正文写 `settings.json`（复数）且未给字段，属笔误。工厂同时生成 `setting.json` 与 `settings.json` 双文件兜底，字段一律用 `agent`（`leadAgent` 只属于 `plugin.json.teamInfo`）。2026-12-03 上传实测曾因 `leadAgent` 报错，已修复。
5. **统一品牌 logo（2026-12-19 起）**：所有转化产物使用工厂包根 `fengling-logo.png`（512×512、147KB）作统一品牌标识——专家团作为团队头像（`avatars/team.png`，成员头像仍为几何占位图）；skill 作为包根 `logo.png` 并在 SKILL.md 顶部引用。均符合 512×512、PNG、≤500KB 规范。成员头像为占位图，上架前可替换。

## 七、规范依据

所有字段与硬规则依据本地知识库 `04-专家与专家团.md`（源自 `https://open.workbuddy.cn/docs/expert-team`）：
`displayDescription.zh` 中文 40–50 字、`tags` 固定 3 个、`quickPrompts` 固定 3 个、`defaultInitPrompt` 与 `quickPrompts[0]` 一致、主理人文件名带团队前缀、`members` 数组含 6 人。
