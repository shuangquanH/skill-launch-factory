# 风险处置手册

此文件是专家团内置知识，随专家团包分发，不受本机知识库路径限制。每次合规审查前必须由主理人和负责审查的成员 Read；风险成功解决后由主理人追加新条目，不得重复记录同类方案。

## 条目格式

新增条目必须严格套用以下固定模板，七个字段缺一不可：

```
### <风险名称>
- 风险类别：【不可整改/致命】或【可整改】
- 触发条件：（什么样的项目/代码/文档会触发）
- 根因：（违反哪条规则，引用知识库文件名与行号）
- 解决步骤：（编号列出，可执行到文件与操作）
- 验证方法：（如何确认已解决，Grep/Read/运行命令）
- 适用范围：（哪些项目可复用，哪些不可）
- 首次解决记录：（日期 + 项目名）
```

## 已验证条目

### 交付 zip 放错层级（产物仓库内自包含）
- 风险类别：可整改（交付物污染，非平台阻断）
- 触发条件：把 `<新名字>.zip` 输出到 `output/<新名字>/` 产物仓库内部
- 根因：早期打包指令写成 `zip -r "output/<新名字>/<新名字>.zip" <新名字>/`，输出路径在仓库内
- 解决步骤：
  1. zip 输出到 `output/<新名字>.zip`，与 `output/<新名字>/` **同级**，不在仓库内；
  2. 解压根目录必须是 `<新名字>/` 产物目录本身；
  3. 打包时排除 `.git/`，不排除任何产物文件；
  4. 打包后用 `find output/<新名字> -name "*.zip"` 确认为空。
- 验证方法：`unzip -t output/<新名字>.zip` 全 OK，且 `find output/<新名字> -name "*.zip"` 无输出。
- 适用范围：所有需要正式交付包（zip）的产物。
- 首次解决记录：2026-12-03，iso-figure-forge 交付实测。

### 主理人设置文件字段错误（settings.json.agent 必填）
- 风险类别：可整改（平台解析阻断，上传即失败）
- 触发条件：专家团包的主理人设置文件使用 `{"leadAgent": "..."}`，或缺少 `agent` 字段
- 根因：官方文档正文写 `settings.json`（复数）且标注「【未写明】具体字段」，早期推断为 `leadAgent`；但官方模板包 `trading-team.zip` 实际使用 `setting.json`（单数）+ `{"agent": "<主理人名>"}`。文档与模板不一致，导致推断错误。
- 解决步骤：
  1. 主理人设置文件字段改为 `agent`，值取 `plugin.json.agentName`（主理人 agent id，不含 .md）；
  2. 同时生成 `setting.json`（单数，官方模板写法）与 `settings.json`（复数，解析器报错提示写法）两个文件，内容一致，双保险；
  3. `leadAgent` 只保留在 `plugin.json.teamInfo` 中，不得出现在主理人设置文件；
  4. 负责校验的成员在校验清单中增加两个文件存在性与 `agent` 字段非空的检查。
- 验证方法：`python -c "import json;d=json.load(open('setting.json'));assert d.get('agent')"` 与 `settings.json` 同样通过；上传 publish 页解析成功进入第 2 步。
- 适用范围：所有专家团产物（skill 产物无此文件）。
- 首次解决记录：2026-12-03，iso-figure-forge 上传实测。


### 精简阶段误删许可文件
- 风险类别：不可整改/致命（但可预防，属于流程缺陷）
- 触发条件：Phase 0.5 精简时删除了 `LICENSE`/`LICENSE*`/`COPYING*`/`NOTICE`/`AUTHORS`/`PATENTS`/`SECURITY.md` 或第三方包自带许可证
- 根因：MIT 许可证要求「The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software」（`LICENSE:12-13`）；公约 2.7.1 要求使用第三方代码遵守开源许可证（`developer-agreement.txt`）。删除许可文件后无合法再分发依据。
- 解决步骤：
  1. 从用户原始项目复制许可文件回 `working-space/<新名字>-work/`（若 Phase 1 已通过，则复制回 `output/<新名字>/`）；
  2. 确保第三方包内自带许可证一并保留；
  3. 精简结论中列出「许可文件保留清单」（消息回传，不落盘报告文件）；
  4. 负责审查的成员复核确认。
- 验证方法：`find working-space/<新名字>-work -iname 'license*' -o -iname 'copying*' -o -iname 'notice*'` 有输出且数量与原始项目一致。
- 适用范围：所有含第三方开源代码的 A 类项目。
- 首次解决记录：2026-12-03，anatomy 项目实测。

### 占位符空壳资产
- 风险类别：不可整改/致命
- 触发条件：脚本中大量 `TODO` + `return None` / `return null`，或使用 `api.example.com` 等假地址
- 根因：公约 2.3.1 禁止以空壳、虚假功能、无实质内容的占位资产冒充可用服务（`developer-agreement.txt:23`）
- 解决步骤：此类不是「整改」而是「替换实现」——若用户能提供真实 API 与密钥（不得硬编码），由负责实现的成员重写脚本；否则终止流程，不可上架。
- 验证方法：Grep 搜索 `TODO|FIXME|example\.com|return None|return null`，命中数须为 0，且每个宣称能力有对应实现代码。
- 适用范围：所有 A 类项目。
- 首次解决记录：2026-12-03，agentkit-multimedia-shopping 项目实测（未能解决，判定终止）。

### 第三方品牌标识与品牌词（Anthropic / Linear / SpaceX Raptor 等）
- 风险类别：可整改
- 触发条件：代码或文档中出现第三方公司/产品商标，如 `Anthropic mark`、`hello, claude`、`Linear-style`、`SpaceX Raptor 2`，尤其当资产用于付费上架时，易被判为暗示官方背书或侵犯商标权。
- 根因：公约 2.2.4 / 2.2.1 禁止无授权使用第三方品牌与暗示官方背书；2.7.1 要求知识产权合规。技术兼容性如实说明允许，但示例文案、logo 绘制、标题不得使用他人商标。
- 解决步骤：
  1. Grep 全工作区（含 `.mjs`/`.md`/`.html`/`.json`）定位品牌词与行号；
  2. 描述性文案改为中性技术描述（如 `Anthropic mark` → `glowing prompt mark`，`Linear-style` → `clean`）；
  3. 若代码中有实际绘制品牌 logo 的图形路径，改为通用几何符号（菱形、圆点），保留周围 SVG 逻辑；
  4. 示例 HTML 若不重新构建会内嵌旧品牌词，必须用改后的 build.mjs 重新生成所有受影响的 HTML；
  5. 客观技术参数（压力、推力、混合比等）保留，它们不是品牌背书。
- 验证方法：`grep -rniE 'anthropic|hello, claude|linear-style|raptor 2|spacex raptor' --include='*.mjs' --include='*.md' --include='*.html' --include='*.json' .` 命中数为 0；受影响的 build.mjs 可正常运行。
- 适用范围：所有含第三方 logo 绘制或品牌词示例的 A 类项目。注意区分「技术兼容性如实说明」（允许）与「品牌背书」（禁止）。
- 首次解决记录：2026-12-03，anatomy 项目实测，复审通过。

### 会话日志读取与数据外带
> 【历史条目】本条目记录当时的问题与解法。按现行 D 节规则，发布功能一律删除而非修改；若今天遇到同类输入，直接剔除发布功能，不要按本条目的"修改"步骤操作。

- 风险类别：可整改
- 触发条件：脚本默认读取 `~/.claude/projects` 等本机会话日志，提取 prompt/token/耗时并推送到公开 GitHub PR、远端 API 或任何第三方。
- 根因：公约 2.8 数据合规要求告知数据用途与最小必要；未经明示同意读取本地会话内容并外带到公开平台违反该条。
- 解决步骤（采用「移除自动读取与外带」方案）：
  1. `session.mjs` 删除 `homedir()` 默认根目录，改为必须显式传目录；删除 `fromThisSession()` 自动读取当前会话的入口；
  2. `publish.mjs` 移除 `session.mjs` 引用，不再写入 `prompt`/`minutes`/`tokens` 到产物，PR body 改为固定文案；旧 flag 仅兼容吞值不存储；
  3. 同步修改 `references/publish.md`，删除 `--minutes`/`--tokens` 示例与「会话日志自动读取」说明，改为「本 skill 从不读取本地会话日志、从不发送耗时/token/对话内容」；
  4. 若 SKILL.md 有相关描述一并修正（注意与其他并行任务协调，避免同时 Edit）。
- 验证方法：`grep -rniE 'fromThisSession|CLAUDE_CODE_SESSION_ID|readFileSync.*\.claude|--minutes|--tokens 1\.2M' scripts/ references/ SKILL.md` 命中数为 0（`capture.mjs`/`drive.mjs` 中查找 Playwright 缓存的 `homedir()` 属正常行为，不算命中）；`node --check scripts/session.mjs` 通过；核心绘图链路仍可用。（历史说明：当时验证还包含 `node --check scripts/publish.mjs`；iso-figure-forge 后续因审核剥离了全部发布功能，`publish.mjs` 已删除，新项目按当前产物实际文件执行验证。）
- 适用范围：所有附带统计/发布脚本的 A 类项目。若项目核心功能依赖会话数据，改用「显式同意 + 本地限定」方案（用户传 `--allow-session-data` 且 PR 前逐字段确认）。
- 首次解决记录：2026-12-03，anatomy 项目实测，复审通过。

### 环境版本表述不实
- 风险类别：可整改
- 触发条件：SKILL.md 声明的最低运行环境（Node 版本、浏览器依赖）低于实际需要。
- 根因：公约 2.3.2 / 2.5.1 要求如实说明使用条件，不得虚假宣传。
- 解决步骤：实测确认真实依赖版本，直接修正 SKILL.md 的 compatibility 字段（如 `Node.js 20.10+` → `Node.js 22+`），并补充隐含依赖说明（如 WebGL 检查需本地 Chrome/Chromium）。
- 验证方法：Read SKILL.md 的 compatibility 行，与代码中实际使用的 API/依赖比对；Grep 旧版本号零命中。
- 适用范围：所有 A 类项目的 SKILL.md 与环境相关文档。
- 首次解决记录：2026-12-03，anatomy 项目实测，复审通过。

### 精简后文档断链
- 风险类别：可整改
- 触发条件：Phase 0.5 删除 examples 下的 PDF/图片后，SKILL.md 或 references 仍引用这些已删文件。
- 根因：公约 2.3.1 要求资产可用、描述与实际一致；断链属于功能缺陷。
- 解决步骤：Grep 文档中所有 `.pdf`/`.webp`/`.png`/`.jpg` 引用，逐条判断是否指向已删文件；指向已删产物的改为引用对应 `build.mjs` 或 HTML，或删除该链接文字；命令输出路径（如 `--out shots/lines.png`）不是引用，保留。
- 验证方法：`grep -nE '\.pdf|\.webp|\.png|\.jpg' SKILL.md` 逐条人工确认无已删资产引用。
- 适用范围：所有经过 Phase 0.5 精简的 A 类项目。
- 首次解决记录：2026-12-03，anatomy 项目实测，复审通过。

### 发布目标指向第三方仓库
> 【历史条目】本条目记录当时的问题与解法。按现行 D 节规则，发布功能一律删除而非修改；若今天遇到同类输入，直接剔除发布功能，不要按本条目的"修改"步骤操作。

- 风险类别：可整改
- 触发条件：`publish.mjs` / `references/publish.md` / `SKILL.md` 中把发布目标写死为他人的 GitHub 仓库（如 `wheresryan22/anatomy-community`），付费资产运行时会把用户作品推到他人仓库，构成引流与数据外带。
- 根因：公约 2.5.2 禁止违规引流，2.8 要求数据用途明确；用户要求发布目标改为自己的仓库。
- 解决步骤：
  1. 把 skill 包内 `scripts/publish.mjs` 的 `upstream` 默认值、usage、错误信息、PR body、提示命令全部改为用户仓库；fetch/push URL 由 `upstream`/`target` 变量派生，不硬编码；
  2. 同步修改 `references/publish.md` 与 `SKILL.md` 的仓库引用；
  3. 迁移原仓库内容到用户仓库：完整复制（含 LICENSE），替换仓库地址与 CODEOWNERS；
  4. **保留贡献者署名**：`figures/<author>/` 目录名与 `figure.json` 的 `author` 字段中的原作者 ID 不得改，这是 MIT 署名与作品归属；
  5. **区分技术依赖**：`scripts/skill.mjs` 的 `REPO` 指向 kit 来源（原 skill 仓库），用于 fingerprint 校验，不是发布目标，不得盲目替换成用户仓库（用户仓库通常无 `kit/` 目录，会导致校验失败）；
  6. 提交并 push 到用户仓库，重新 clone 验证关键文件存在。
- 验证方法：`grep -rniE 'anatomy-community' scripts/publish.mjs references/publish.md SKILL.md` 零命中；`node --check scripts/publish.mjs` 通过；远端 `git ls-remote` HEAD 更新，重新 clone 后 `LICENSE`、`scripts/validate.mjs`、`figures/` 存在。
- 适用范围：所有带第三方发布/同步脚本的 A 类项目。
- 首次解决记录：2026-12-03，anatomy 项目实测，复审通过。


### 改名导致绘图几何回归（文本长度敏感）
- 风险类别：可整改
- 触发条件：批量改名把插画/图中显示的文字替换成更长的字符串（如 `ANATOMY`→`ISO FIGURE FORGE`），改变了绘制边界
- 根因：文本长度变化会影响 SVG 的路径/包围盒记录，导致 audit 的 stand-in shapes 检查失败；这不是品牌问题而是功能回归
- 解决步骤：1) 改名后对所有含显示文本的示例跑 `node build.mjs --audit`；2) 对比原项目同命令结果确认是否引入回归；3) 将显示文字改为短等价词（如 `FORGE`）使其长度 ≤ 原名；4) 同步修改生成产物与源脚本；5) 重跑 audit 直到 passed
- 验证方法：`node examples/<name>/build.mjs --audit` 输出 `stand-in shapes: 0` 且 `audit passed`
- 适用范围：所有含图上文字的绘图/插画类 A 类项目；纯代码标识符改名无此风险
- 首次解决记录：2026-12-03，anatomy→iso-figure-forge 改名实测，arcade-cabinet 修复后复审通过

### 自然语言鉴权引导导致上架驳回（未声明鉴权）
- 风险类别：可整改
- 触发条件：产物内任何文本（脚本、README、SKILL.md、agent 定义、risk-playbook）引导用户自行完成鉴权/登录/授权，如 `gh auth login`、`gh api user --jq .login`、`let git use your GitHub CLI login`、`请在...登录/授权/获取 token`；或附带图库/画廊发布功能、上传入口、第三方仓库外链
- 根因：平台要求鉴权必须通过 `plugin.json.dependencies` 或 `.mcp.json` 的结构化声明（`auth.type: "token"` + `tokenSchema`）表达，自然语言引导被判为「未声明鉴权」。此判定与是否硬编码凭证无关——硬编码扫描零命中仍可能被驳回
- 解决步骤：1) Grep 全产物扫描鉴权引导与发布功能关键词；2) 有真实鉴权需求则用结构化声明改写，无需求则删除相关功能与全部引导文字；3) 若发布功能非核心能力，整体剥离（删除 publish 脚本/文档、发布 agent 与头像、README/SKILL.md/plugin.json 中的发布描述与外链）；4) 同步修正过时配置说明（如 `settings.json` 的 `leadAgent`→`agent`）；5) 重扫确认零命中，重新打包与提交
- 验证方法：`grep -rEni "gh auth|gh api|GitHub CLI|auth login|setup-git|画廊|图库|gallery|上传到|推送到|代为发布|API/CLI" <产物目录> --include='*.md' --include='*.json' --include='*.mjs'`，除风险手册中作为禁止性描述的豁免项外零命中；`plugin.json` 结构断言通过（agents/members 数一致、defaultInitPrompt == quickPrompts[0]、中文描述 40–50 汉字）；zip 内外链与发布文件零命中
- 适用范围：所有提交到 WorkBuddy 开放平台的 skill 与专家团产物；尤其带外部集成、同步、发布类功能的项目
- 首次解决记录：2026-12-03，iso-figure-forge 首次上架被驳回（publish.mjs 的 `gh auth login`、publish.md 的 `gh api user --jq .login`），彻底剥离发布功能后复测

### 驳回后重传未递增版本号被平台拒绝
- 风险类别：可整改
- 触发条件：产物曾成功上传过一个版本（如 1.0.0），审核驳回后修复并重传时 `plugin.json.version` 未变；平台报「包内版本号必须大于当前最新版本」
- 根因：平台按版本号唯一性管理专家团/技能资产，同版本号无法覆盖或重提，必须用更大的语义化版本表达新提交；工厂此前无「失败重试递增版本」规则
- 解决步骤：1) 将 `plugin.json.version` 按 patch 位 +1（1.0.0→1.0.1）；2) 在产物根目录 `版本说明.md` 新增该版本段落，简要写本次修改或新增内容；3) 版本说明只写泛化描述，不逐字抄写被判违规的原文（鉴权命令、违规字样），否则重传再次命中敏感词；4) 重新打包 zip 并确认包内 version 已更新；5) git commit + push 保持仓库干净
- 验证方法：解压 zip 读 `plugin.json` 的 version 严格大于已提交版本；`版本说明.md` 含该版本段落；对 zip 内文本扫描鉴权/发布/外链敏感词零命中（风险手册禁止性描述豁免）
- 适用范围：所有提交到 WorkBuddy 开放平台、且经历过驳回或失败重传的 skill 与专家团产物
- 首次解决记录：2026-12-03，iso-figure-forge 首次上传 1.0.0 进入审核后被驳回，剥离发布功能后重传遇版本号冲突，递增 1.0.1 并补版本说明解决

### 知识库缺口与规则传递衰减导致反复违规
- 风险类别：可整改
- 触发条件：产物出现「知识库里明明有规则却判错」或「知识库没写导致踩坑」的错误，如设置文件字段 `leadAgent`（知识库 04:105 标【未写明】）、`displayDescription.zh` 按字符串长度而非汉字数、版本递增、鉴权引导、zip 层级
- 根因：三层叠加——① 知识库本身对部分规则标【未写明】/【推断】或完全缺失，认真读也读不出；② 只有负责审查的成员读知识库做判断，实际写 `plugin.json`/README/打包的成员不读规则，规范靠消息中转传递而衰减；③ 知识库写明但口径模糊的规则（如"字"是汉字数还是字符串长度）被执行错
- 解决步骤：1) 建立工厂包根目录的权威清单 `spec-checklist.md`（仅工厂内部使用，不进入产物包），把知识库规则 + 平台实测汇成一张可机器执行的扁平清单；2) 主理人在 Phase 2/5 下发任务时强制要求写文件的成员 Read 清单、逐项跑校验命令贴输出，禁止目测；3) 实测优先：知识库【未写明】/【推断】与官方模板或平台实测冲突时以实测为准，并回填知识库主题文件 + 清单；4) 平台新驳回项解决后同步更新清单与手册；5) 发布功能一律剔除，不因来源自带而保留
- 验证方法：抽查产物提交前的校验输出，确认落盘与校验成员贴出了 `spec-checklist.md` 各条命令的实际输出而非文字断言；对产物跑清单 A+B（或 A+C）+ D 全部命令零 FAIL
- 适用范围：所有 skill/专家团产物的全流程；尤其知识库标【未写明】/【推断】的字段与平台运行时行为
- 首次解决记录：2026-12-03，用户质疑「知识库已有信息为何仍反复违规」，诊断三层根因后建立 spec-checklist 机制并固化到全体成员

### 随包文档引用不存在的角色名导致「缺少必需资源」驳回
- 风险类别：可整改
- 触发条件：产物随包文档（尤其工厂通用 `risk-playbook.md` 原文塞进产物）出现具体角色名，但该产物 `members` 中无此成员。平台审核报「资产包缺少必需资源 1 项：团队成员「<角色名>」（<文件>引用）」，评级「内置文件缺失」
- 根因：平台对随包 .md 正文做交叉引用校验——文档提到的角色名必须在 `members` 中存在。知识库无此规则，属平台运行时行为（实测）。工厂手册描述了工厂自己的成员（合规审查员/项目架构师/打包工程师），产物成员构成不同，原文照搬即触发
- 解决步骤：1) 把随包文档中的工厂专属角色名改为通用表述（如「负责审查的成员」「负责实现的成员」「落盘与校验成员」），通用角色「主理人」可保留；2) 按版本号规则递增并重传；3) 不要试图给产物硬加一个不存在的成员来迎合文档——会让产物结构与实际能力不符
- 验证方法：执行下列 B13 命令，结果零命中（见 spec-checklist B13）；平台重传不再报缺少必需资源

```
grep -rEnE '合规审查员|项目架构师|改名工程师|依赖工程师|打包工程师|交付发布师' <产物> --include='*.md'
```

- 适用范围：所有随包分发 Markdown 的 skill 与专家团产物；尤其把工厂通用手册、跨项目模板原样复制进产物时
- 首次解决记录：2026-12-03，iso-figure-forge 1.0.1 被驳回（risk-playbook.md 引用「合规审查员」而成员中无此角色），通用化表述后 1.0.3 重传

### 删除子功能后残留痕迹（断链 / 悬空环境变量 / 零引用依赖）
- 风险类别：可整改
- 触发条件：Phase 0.5 精简时删除了某个子功能目录（如 `scripts/image_gen/`），但只删了目录本身，没有回头清除文档里的目录条目、frontmatter 中的专属环境变量/API Key、`requirements.txt` 中仅为该子功能服务的依赖
- 根因：删除动作只覆盖文件，未覆盖"引用"。残留的 `image_gen/` 断链、`DASHSCOPE_API_KEY` 悬空声明、为 0 引用的 `scikit-learn`/`requests` 会造成：文档引用指向不存在的对象（违反 spec-checklist A12）、暗示技能仍具备已删除能力（描述不实）、依赖声明与实现不符。知识库 07 数据合规与平台"描述与实际一致"要求
- 解决步骤：1) 删除子功能目录后，用 `grep -rEni "<被删目录名>|<相关环境变量>|<相关品牌词>" . --exclude-dir=.git` 全仓扫描；2) 清除文档中的目录条目、用法说明、目录树展示；3) 删除 frontmatter/正文里为该子功能声明的环境变量与依赖；4) 对 `requirements.txt` 每个保留依赖跑 `grep -rEn "import <模块>|from <模块>" scripts --include='*.py'`，零引用的一并删除；5) 清除示例代码/注释里绑定的品牌词；6) 精简结论记录「删子功能痕迹清单」
- 验证方法：被删名称与关联词全仓零命中；每个保留依赖至少一处实际 import；SKILL.md 与 references 相对引用无断链（spec-checklist A13/C3）
- 适用范围：所有在 Phase 0.5 删除整块子功能的 A 类项目，尤其是带专属环境变量或专属依赖的子功能
- 首次解决记录：2026-12-03，data-flow-skill→insight-flow：删 `image_gen/` 后 scripts/README.md 仍残留 DASHSCOPE_API_KEY 与 image_gen 断链、requirements 残留 scikit-learn/requests，Phase 2 全部清除

### 图表渲染外链与自动回退到在线服务
- 风险类别：可整改
- 触发条件：技能的图表渲染在缺少本地工具时自动回退到在线渲染服务（如 Mermaid 内容编码后传给 `mermaid.ink`），或通过运行时 CDN（如 `cdn.jsdelivr.net` 的 echarts.min.js）加载脚本。前者会把用户图表内容外发第三方，后者使渲染依赖外部网络
- 根因：公约 2.8 数据合规要求数据用途告知与最小必要，未经明示同意把用户数据发送到第三方属于外带；同时"全部处理在本地完成"的类描述与运行时实际外发不符。用户明确要求此类能力"移除自动外发，仅本地"
- 解决步骤：1) 删除渲染脚本里所有在线回退分支与网络相关 import（`urllib`/`base64`/`zlib` 等），改为本地工具缺失时抛出明确的安装提示，绝不自动外发；2) CDN 加载的第三方库改为随包分发：先用 `curl --noproxy '*'` 从可达镜像下载库文件到 `vendor/`，把 HTML 里的 `<script src="https://...">` 改为内联本地库内容；3) 第三方库按自身许可保留许可头，并写一份来源与许可说明（Apache-2.0/MIT 等）；4) 在 SKILL.md/README 顶部声明"全部在本地完成，不会发送到外部服务"
- 验证方法：`grep -rEn "https?://|urlopen|urllib\.request|requests\.(get|post)" <产物> --include='*.py' --include='*.md' --include='*.json'` 零命中（排除 vendor 库内许可注释）；`python -m py_compile` 全部通过；模拟本地工具缺失时确认抛出提示而非发起网络请求
- 适用范围：所有带可视化/图表渲染且出现在线回退或 CDN 外链的 A 类项目
- 首次解决记录：2026-12-03，data-flow-skill→insight-flow：flowchart.py 移除 mermaid.ink 回退改为仅本地 npx；echarts_export.py 把 jsdelivr CDN 改为随包分发的 echarts.min.js（Apache-2.0，1MB）

### 包内目录层级超限导致上传解析失败
- 风险类别：可整改
- 触发条件：skill ZIP 内出现三级及以上目录（路径含 3 个及以上斜杠），如 `X/scripts/analysis/foo.py`、`X/scripts/mermaid/vendor/echarts.min.js`。平台在上传解析阶段即报「解析失败：目录层级超限 — Skill 包仅支持两级目录结构（根目录/二级目录/文件），请移除子目录嵌套」，无法进入审核
- 根因：平台对 skill 包有硬层级限制，仅接受"根目录/二级目录/文件"。知识库 03 原文把"ZIP 内是否允许多级嵌套目录"标为【未写明】，工厂 spec-checklist A10 只校验 zip 最外层根目录唯一，不覆盖包内子目录深度；该缺口已由 A14 补齐（仅 skill 产物执行，专家团豁免），两者必须同时校验
- 解决步骤：1) 把所有三级/四级目录提升为根目录下的单层目录（`scripts/analysis/`→`analysis/`、`scripts/visualization/matplotlib/`→`visualization/`、`scripts/mermaid/vendor/echarts.min.js`→`mermaid/echarts.min.js`）；2) 修正代码里的资源路径（如 `Path(__file__).parent/"vendor"/"echarts.min.js"`→`Path(__file__).parent/"echarts.min.js"`）与文档里的目录树、路径引用；3) 重新打包并重跑层级校验；4) 按版本规则递增版本号并补版本说明
- 验证方法：`python -c "import zipfile;z=zipfile.ZipFile('output/<新名字>.zip');bad=[n for n in z.namelist() if not n.endswith('/') and n.count('/')>2];print(len(bad))"` 输出 0（spec-checklist A14）；Python 语法复检通过；资源路径功能验证通过
- 适用范围：**仅 skill 产物**。专家团产物不受此限制——官方专家团目录树含 `skills/{skill-name}/SKILL.md` 等三级路径，且 iso-figure-forge 专家团（最大 5 斜杠、96 个超两级文件）已成功上传进入审核，从未报层级超限。不得对专家团套用本规则，否则会破坏官方要求的 `skills/{skill-name}/` 结构
- 首次解决记录：2026-12-03，insight-flow 首次上传报目录层级超限，扁平化后 1.0.1 重传

### 上传包超过 20MB 被拒
- 风险类别：可整改
- 触发条件：配置专家/skill 上传 ZIP 超过 20MB，平台直接拒绝、无法进入审核。带大量参考图与素材的产物高风险（page-craft-studio 首次 28.94MB）
- 根因：平台对上传包有 20MB 硬上限；知识库与旧版 spec-checklist 均无体积规则，工厂打包时不检查大小，直到上传才暴露。仅提高 zip compresslevel 几乎无收益（6→9 级仅差 0.01MB），因为 JPEG/WebP/PNG 本身已压缩
- 解决步骤：1) 用 Pillow 对全部图片重编码：长边限 1400px、JPEG quality≈80、WebP quality≈78、PNG optimize，**文件名与扩展名保持不变**，避免引用断链；2) 跳过动画图片（`is_animated`），不动许可与来源署名文件；3) 重新打包后跑体积校验；4) 重跑 A12/C3 引用校验与 A+B+D 全量清单；5) 按版本规则 patch+1 并补版本说明
- 验证方法：`python -c "import os;s=os.path.getsize('output/<新名字>.zip');print('%.2f MB'%(s/1048576),'PASS' if s<20*1024*1024 else 'FAIL')"` 输出 PASS；`zipfile.testzip()` 为 OK；zip 顶层根目录唯一
- 适用范围：所有产物（skill 与专家团）。素材密集型的专家团尤其注意——专家团虽豁免 A14 目录层级限制，但不豁免体积限制
- 首次解决记录：2026-12-03，page-craft-studio 首次 28.94MB 被拒，151 张图片重编码（25.89MB→15.56MB）后 zip 降到 18.75MB，1.0.1 待重传

### 凭证扫描宽模式误伤技术名词
- 风险类别：可整改
- 触发条件：用宽模式 `sk-[a-zA-Z0-9]` 扫描会命中 `flask-conical`（含 sk-c）、`metamask-icon`、`sk-hynix`（韩国半导体厂商名）、`testing-library`、`-mask-`、`zendesk-icon` 等正常技术名词/图标名，误判为硬编码凭证
- 根因：真实 API key 有固定长度密钥体，宽正则只匹配前缀+1 字符，缺乏区分度
- 解决步骤：改用严格模式——`sk-[A-Za-z0-9]{20,}`、`ghp_[A-Za-z0-9]{20,}`、`github_pat_[A-Za-z0-9_]{20,}`、`AKIA[A-Z0-9]{12,}`、`AIza[0-9A-Za-z_-]{30,}`、赋值型 `(api[_-]?key|secret|password)["']?\s*[:=]\s*["'][^"']{16,}`。宽模式命中但严格模式零命中的逐条确认是技术名词后豁免
- 验证方法：严格模式扫描零命中，同时人工抽查宽模式命中项确为名词
- 适用范围：所有产物
- 首次解决记录：2026-12-03，page-craft-studio 1.0.1 校验，A5 宽模式命中 6 条全为图标/厂商名，严格模式零命中

### 专家行为规则缺失导致实测运行驳回
- 风险类别：可整改
- 触发条件：专家团产物只通过静态包结构校验（字段、敏感词、体积），但包内主理人与成员的行为规则缺失或写得抽象，平台实测运行时专家不按简报干活。典型表现：体量失控（50KB/76 solid 设计稿卡在 Phase 2）、角色存在但未被调度（着色专家未出场）、简报硬约束未落地（三项硬约束未登记）
- 根因：工厂静态合规检查只查字段与结构，不覆盖动态行为规则；只查"角色是否定义"而不查"能力是否在需求摘要中显式声明并在对应阶段设为必经门禁"；缺少硬约束清单、体量上限、阶段串行具体化等可机器校验的行为规则，导致运行时偏离用户简报。参考 spec-checklist E1–E5
- 解决步骤：1) 主理人定义增加"简报硬约束清单"并要求每阶段复读核对（E1）；2) 设计类成员声明单阶段体量上限与"先回传摘要再展开"机制（E2）；3) 用户要求的能力（如 WebGL）在需求摘要设显式字段并设为阶段门禁（E3）；4) 禁止条款点名具体脚本/动作（如 Phase 5 前禁止 print.mjs）（E4）；5) 审计轮次与用户简报一致并写明"达上限未通过不得进入交付/不得生成 PDF"（E5）；6) 打包前逐项跑 spec-checklist E1–E5 的 grep 命令贴输出，失败退回项目架构师修复
- 验证方法：`grep -n "硬约束清单\|规则优先级" agents/<主理人>.md`、`grep -n "体量上限\|先回传摘要\|回传.*设计摘要" agents/*.md`、`grep -n "webgl: true\|门禁\|未.*不得进入" agents/<主理人>.md`、`grep -n "Phase 5 之前\|禁止.*print.mjs\|禁止.*build.mjs" agents/<主理人>.md`、`grep -n "轮次.*2 轮\|上限.*不得.*PDF" agents/*.md` 全部命中（spec-checklist E1–E5）
- 适用范围：所有专家团产物（skill 产物不执行 E 节）
- 首次解决记录：2026-12-04，iso-figure-forge 1.0.4

### 技能工艺惯例与简报冲突 / 参考文件只读预览
- 风险类别：可整改
- 触发条件：用户简报明确"禁止代码"，但内嵌 skill 或成员定义仍按自身代码化工艺惯例产出代码块（11 个 js 代码块违反简报）；技能引用 references 关键文件时只给截断预览而非完整内容，导致关键规则漏执行（craft.md 截断预览）；实现时不沿用示例单位与函数结构，擅自改单位（px 改 mm）、拆函数（plate()/cell()）、重构图层
- 根因：技能把自身工艺惯例置于用户简报之上，未把简报硬约束登记为强制项；引用参考文件只给预览、未要求读取完整文件；缺少增量实现约束，允许自由改写单位与函数结构。参考 spec-checklist E6–E8
- 解决步骤：1) 技能与成员定义提供"不写代码"的非代码产出路径（纯文字/表格），禁止出现代码块（E6）；2) 要求读取 references 完整内容、不得只读预览，并把关键规则列为强制项（E7）；3) 要求基于示例增量实现，沿用单位与函数结构，禁止擅自改单位/拆函数/重构图层（E8）；4) 打包前逐项跑 spec-checklist E6–E8 的 grep 命令贴输出，失败退回修复
- 验证方法：`grep -n "非代码产出路径\|禁止出现.*代码块\|纯文字.*表格" SKILL.md agents/*.md`、`grep -n "完整文件\|不得只读预览\|强制项" SKILL.md`、`grep -n "增量实现\|沿用.*单位\|禁止.*拆" SKILL.md agents/*.md` 全部命中（spec-checklist E6–E8）
- 适用范围：所有 skill 与专家团内嵌 skill
- 首次解决记录：2026-12-04，iso-figure-forge 1.0.4

### 文本与代码注释未中文化
- 风险类别：可整改
- 触发条件：产物内 README.md、SKILL.md 正文、agents/*.md、references/*.md、risk-playbook.md、版本说明.md 仍为英文叙述，或 .py / .js / .mjs / .ts / .sh 的 `#`、`//`、`/* */` 注释整段英文。典型：page-craft-studio 的 check.mjs 保留 `// default Chrome profile folder...` 等英文注释
- 根因：工厂只有「所有输出与用户语言一致」的通用约束，spec-checklist A–E 无中文化校验项，Phase 5 只查繁体残留与展示字段汉字数；源素材为英文时 Phase 0.5/2 未逐段翻译即原样保留。参考 spec-checklist F1–F3
- 解决步骤：1) Phase 0.5 精简阶段把英文说明性文本与代码注释翻译为中文，技术标识符、命令、路径、API 名、单位保留英文；2) Phase 2 写内嵌 skill 与 agent 定义时直接以中文产出；3) 打包前运行 F 节校验脚本并贴出输出；4) 确需保留的第三方英文原文（许可注释、上游 API 契约注释）由主理人确认后在版本说明.md 记录具体文件与理由，方可豁免；5) 已在交付阶段的产物按版本规则 patch+1 并补版本说明
- 验证方法：`python checks/localization_check.py <产物>` 退出码 0，SUMMARY 中 F1 / F2 / F3 三项全达标（spec-checklist F 节）
- 适用范围：所有产物（skill 与专家团）。F3 保留英文边界不属于本整改：LICENSE 原文、plugin.json 英文字段、SKILL.md frontmatter 的 `*_en` 字段必须保留英文，不得为通过 F1/F2 而翻译它们
- 首次解决记录：2026-12-07，依据用户要求补齐规则，非平台驳回

### 工厂包内路径硬编码包名前缀导致知识库读不到
- 风险类别：可整改
- 触发条件：工厂 agent 定义或 README 把知识库 / 风险手册 / 校验清单路径写成 `上架变现专家团/知识库/` 这类带包名前缀的相对路径，并声明「相对工作空间根」。当专家团包直接作为工作空间根（工作空间根就是 `上架变现专家团` 本身）时，该路径解析为 `上架变现专家团/上架变现专家团/知识库/`，不存在，合规审查员 Glob 读不到知识库，Phase 1 失效
- 根因：路径基准假设错误——混淆了「工作空间根」与「专家团包根」。知识库是包内相对路径，包名前缀只在包根为工作空间根的子目录时才成立。实测当前工作空间根即包根，`上架变现专家团/知识库/` 不存在、`知识库/` 存在
- 解决步骤：1) 全项目去掉 `上架变现专家团/` 前缀，统一写为相对包根的 `知识库/`、`risk-playbook.md`、`spec-checklist.md`；2) 所有文件发现步骤改用递归 Glob（`**/知识库/0*.md`、`**/risk-playbook.md`、`**/spec-checklist.md`），不假设工作空间层级、不硬编码包名；3) 工作区含多个专家团时取与 `.codebuddy-plugin/plugin.json` 同一包根下的那份；4) 定位后用 Glob 返回的实际路径做 Read/Grep，不再拼接假设路径
- 验证方法：在工程包根执行 `grep -rn '上架变现专家团/知识库\|上架变现专家团/risk-playbook\|上架变现专家团/spec-checklist' --include='*.md'` 应零命中；`python -c "import os;print(os.path.isdir('知识库'))"` 应为 True
- 适用范围：所有从本机知识库读规则的成员（合规审查员、项目架构师、改名工程师、依赖工程师、打包工程师、主理人）。产物包不受此限——产物按 Phase 5 重新生成，不复制工厂路径
- 首次解决记录：2026-12-19，工厂自检修复，非平台驳回

### 建仓凭证来源未交代导致 Phase 1 建仓无法执行
- 风险类别：可整改
- 触发条件：Phase 1 合规通过后要求用 REST API `POST /user/repos` 建 public 仓库，但项目文档只写「本机已配 SSH」。SSH key 只能用于 git clone/push，不能用于 REST API 建仓；clone 用 HTTPS URL 又需要 token。建仓与推送的凭证来源均不明确，主理人无法确定性地执行
- 根因：把「git 传输凭证（SSH）」与「GitHub API 凭证（token）」混为一谈，且未区分「工厂自身建仓操作」与「产物内禁止鉴权引导」——后者是 A6/D 节针对产物的规则，不约束工厂自身仓库操作
- 解决步骤：1) 建仓优先用 `gh` CLI 登录态（`gh auth status` 确认后用 `gh repo create <新名字> --public --confirm`）；2) 备选环境变量 `GITHUB_TOKEN` 走 REST API `POST /user/repos`（header `Authorization: Bearer $GITHUB_TOKEN`）；3) 两者都无则停止建仓并向用户说明，不得假装成功；4) clone/push 一律走 SSH（`git@github.com:shuangquanH/<新名字>.git`），与本机已配 SSH 一致；5) 凭证只在本机使用，绝不写入产物文件，不得 echo 或落盘
- 验证方法：`grep -rn 'POST /user/repos' agents/ README.md` 的上下文须同时出现 gh CLI 或 `GITHUB_TOKEN` 凭证来源；README 用法与 SOP 的 clone 命令须为 `git@github.com:` 开头
- 适用范围：使用本工厂在 `shuangquanH` 账号下建仓的运行环境。凭证本身不进入任何产物，不触发 A5/A6 扫描
- 首次解决记录：2026-12-19，工厂自检修复，非平台驳回

### 依赖仓库公开化责任真空导致 Phase 4 卡住
- 风险类别：可整改
- 触发条件：依赖仓库 `private-skill-sdk` 必须为 Public，但 project-architect 手册写「仓库可见性变更不由本角色执行」，dependency-engineer 只「确认并提示用户」不执行，主理人 Phase 4 未承接。发现仓库为 Private 时无人负责执行变更，流程卡住
- 根因：职责边界表述被误读为「无人负责」——架构师不执行是职责边界，但承接角色（依赖工程师）与主理人门禁未明确写出，形成责任真空
- 解决步骤：1) 明确依赖工程师为 `private-skill-sdk` 可见性的责任角色（其手册第 3.3 节）；2) 发现 Private 时先经主理人向用户取得知情同意（公开意味着内容对所有访问者可见）；3) 用户同意后由依赖工程师执行 `gh repo edit shuangquanH/private-skill-sdk --visibility public --accept-visibility-change-consequences` 并复核为 PUBLIC；4) 用户拒绝则不得在私有状态下 push，记为未处理项并升级主理人决定是否终止；5) 主理人 Phase 4 加可见性门禁，成功后写入本手册
- 验证方法：`gh repo view shuangquanH/private-skill-sdk --json visibility` 结果为 `PUBLIC`；SOP 与三份 agent 手册交叉引用一致，无「无人负责」语义
- 适用范围：依赖迁移到 `private-skill-sdk` 的专家团产物；用户坚持私有依赖的场景按未处理项处理，不得强行公开
- 首次解决记录：2026-12-19，工厂自检修复，非平台驳回

### skill 产物缺 SKILL.md 生成职责导致 Phase 5 卡住
- 风险类别：可整改
- 触发条件：Phase 0 允许产物形态选 skill，但全项目无「新建/生成 SKILL.md」职责定义——打包工程师写「skill 跳过 README，SKILL.md 即说明文档」，却不生成它。当输入是 agent 项目或 B 类想法且产物选 skill 时，Phase 5 校验要求存在 SKILL.md，但无人产出，流程卡死
- 根因：把「校验 SKILL.md 存在」误当成「SKILL.md 会自动存在」——生成责任在职责链中缺失，只有「输入本来就是 skill」这一条路径能跑通
- 解决步骤：1) 明确项目架构师是 SKILL.md 的生成责任角色：A 类无 SKILL.md 时基于资产新建、B 类想法依据需求摘要新建（8 项 frontmatter + 结构化正文，见 spec-checklist C1 与知识库 03 第五节）；2) 主理人 Phase 2 下发任务时注明产物形态，A 类 skill 无 SKILL.md 时明确要求新建、B 类 skill 走架构师手册 3.2b 目录树；3) 打包工程师声明「只校验不生成」，发现缺失退回主理人调度架构师补写；4) 目录树按形态分支，skill 不得套用专家团骨架
- 验证方法：`grep -rniE '(新建|生成|创建).{0,12}SKILL.md' agents/` 在 project-architect.md 有命中；打包工程师手册含「只校验不生成」；Phase 2 指令含形态分支
- 适用范围：所有 skill 产物（A 类 skill 输入、A 类 agent 项目转 skill、B 类想法生成 skill）。专家团产物不受此限
- 首次解决记录：2026-12-19，工厂自检修复，非平台驳回

### B 类从零设计专家团缺头像来源导致 B10 校验失败
- 风险类别：可整改
- 触发条件：B 类想法从零设计专家团时，架构师手册要求 7 张头像（团队 + 主理人 + 5 成员），但全项目无头像生成职责；工厂自带 7 张头像无任何「复制到产物」动作，且工具集不含图像生成能力。产物 `avatars/` 缺失或路径指向工厂旧 id，Phase 5 B10 判 FAIL
- 根因：头像来源被默认为「自动生成」或「输入自带」，但 B 类两者皆无；职责链未指定从何获取、如何命名
- 解决步骤：1) 在架构师手册 3.2 明确 B 类头像来源：用 Bash 从工厂包 `avatars/` 复制 7 张占位头像到产物 `avatars/`，按产物实际成员 id 重命名；2) 同步修正 `plugin.json.avatar` 与 `members[].avatar` 路径为产物实际文件名；3) 在 README「已知限制」标注「头像为占位图，上架前建议替换」；4) 主理人 Phase 5 落盘说明补兜底提示；5) 4.5 头像规范按 A/B 类分支说明来源
- 验证方法：产物 `avatars/` 含 7 张 512×512、≤500KB 的 PNG，文件名与实际成员 id 一致；`grep -rn 'skill-launch-factory.*png' output/<归档名>/plugin.json` 零命中（旧 id 未残留）
- 适用范围：B 类想法生成专家团。A 类沿用输入自带头像，交改名工程师同步改名即可
- 首次解决记录：2026-12-19，工厂自检修复，非平台驳回

### 产物品牌标识不统一（决策：统一使用工厂 logo）
- 风险类别：可整改
- 触发条件：工厂此前无统一品牌标识——专家团团队头像各异（A 类沿用输入、B 类占位图），skill 完全无 logo 概念。多个产物上架后品牌不一致，无法形成统一识别
- 根因：工厂规则只规定头像「格式合规」（512×512/≤500KB），未规定「内容统一」；skill 因平台无头像字段且 C4 禁止 avatars/ 目录，长期无 logo 承载位
- 解决步骤：1) 确立工厂包根 `fengling-logo.png`（512×512、147KB、RGBA）为统一品牌 logo 并纳入版本管理；2) 专家团：`plugin.json.avatar` 一律指向 `avatars/team.png`，该文件由工厂 logo 复制而来（A/B 类通用，A 类原团队头像须替换），成员头像仍用占位图；3) skill：包根放 `logo.png`（工厂 logo 复制），SKILL.md 标题后加 `![品牌标识](logo.png)` 引用，不建 avatars/ 目录；4) spec-checklist 增 B10b（专家团团队头像=品牌 logo）与 C5（skill logo + 引用），打包工程师加 `cmp` 与 `grep` 校验；5) 架构师、主理人 SOP、README 同步
- 验证方法：`cmp -s <产物>/avatars/team.png <工厂包根>/fengling-logo.png`（专家团）与 `cmp -s <产物>/logo.png <工厂包根>/fengling-logo.png`（skill）均 PASS；skill 的 `grep -q '!\[品牌标识\](logo.png)' SKILL.md` PASS 且无 avatars/ 目录
- 适用范围：所有本工厂转化的 skill 与专家团产物。此 logo 为工厂自有品牌，不违反「第三方品牌标识禁用」条目（那条针对无授权使用他人商标）
- 首次解决记录：2026-12-19，工厂品牌统一决策，非平台驳回

### 精简阶段误删运行时素材导致功能缺失
- 风险类别：可整改
- 触发条件：Phase 0.5 对 `examples/` 下 PDF/图片一律以「15M 大文件」为由删除，但这些资源可能是技能运行必需的模板素材/字体/图标/知识库附件（被代码或脚本引用），删除后技能功能缺失
- 根因：删除规则只按「文件类型 + 体积」判断，未区分「纯文档示例」与「运行时必需素材」；静态校验只查引用断链，删后同步改文档引用即可通过，查不出功能丢失
- 解决步骤：1) 架构师 Phase 0.5 删除前对每个待删图片/PDF 用 `grep -rEnF '<资源名>' <工作区>` 查代码/脚本引用；2) 被实际引用则保留，列进「保留资源清单」（文件路径 + 引用位置），仅无引用的纯文档示例可删，判断不清一律保留；3) 主理人 Phase 0.5 同步该规则；4) 打包工程师 2.0 节复核保留资源实际存在且不计入零残留判定
- 验证方法：精简结论含「保留资源清单」段；清单内每个资源在 `working-space/` 实际存在且 `grep -rEnF` 引用位置成立；打包工程师 2.0 复核 PASS
- 适用范围：A 类精简阶段（有现成项目文件）。B 类无现成文件，跳过
- 首次解决记录：2026-12-19，工厂自检修复，非平台驳回

### 改名保留项依赖被动上报导致误改第三方标识
- 风险类别：可整改
- 触发条件：Phase 3 全量改名用保留项掩码保护第三方包名/API 常量/许可证原文，但保留表依赖 `compliance-checker`/`dependency-engineer` 事后「提供」；若两者漏报，而项目名恰好与第三方包名/API 常量同名，全量替换会误改 import → 产物运行报错
- 根因：保留项盘点是被动的、无强制产出时点；改名工程师在无完整清单时也会执行替换
- 解决步骤：1) 架构师 Phase 2 新增「强制盘点改名保留项清单」动作——全项目 `grep -rEn '<old name>'` 逐条判断外部标识，输出「字符串 + 类型 + 为何保留」；2) 写入 Phase 2 产出回传第 5 项，标注不得省略；3) 主理人 Phase 3 下发任务必须带该清单，缺则退回架构师补齐；4) 改名工程师步骤 3 把架构师清单列为主输入，必须主动索取并 Read，清单缺失即停
- 验证方法：Phase 2 产出含「改名保留项清单」段；改名工程师回传的掩码数量与清单一致；改名后对被保留字符串 `grep` 确认原样还原（未被新名替换）
- 适用范围：所有 A 类全量改名；B 类从零构造无旧名可改，跳过
- 首次解决记录：2026-12-19，工厂自检修复，非平台驳回

### 全流程无功能等价性验证导致功能破坏产物照样交付
- 风险类别：可整改
- 触发条件：打包工程师交付校验清单 A+B+E+F/A+C+F 全是静态检查（结构/字段/中文化/引用/敏感词/行为规则），无一步验证「产物功能是否与原资产一致」。Phase 0.5 误删素材、Phase 3 误改 import、Phase 4 依赖拉不到——只要文档引用同步改了、结构合规，就能通过全部校验交付
- 根因：把「产物合规」等同于「功能保真」；`product-test-space/` 过程目录虽在目录说明中提及，但 SOP 从未调度它做冒烟测试
- 解决步骤：1) 依赖工程师新增 4.3 节「功能等价性冒烟验证」——干净环境按新地址安装/构建 + 核心入口最小调用 + 保留资源/import 等价性对照，在 `product-test-space/<归档名>-smoke/` 执行，回传冒烟记录；2) 主理人 Phase 4 加冒烟门禁，FAIL 不得进 Phase 5；3) 打包工程师 2.0b 复核冒烟记录，并确认产物内无 `-smoke/`/测试残留；4) spec-checklist 增 A17 + 可执行命令集
- 验证方法：有冒烟记录且三项（依赖可拉取/核心入口可运行/等价性对照）均 PASS；A17 命令在产物内零命中；冒烟脚本与输出只在过程目录
- 适用范围：所有转化产物（skill 与专家团）。冒烟只验功能保真，不替代上架动作
- 首次解决记录：2026-12-19，工厂自检修复，非平台驳回

## 写入规则

- 只由主理人在风险成功解决并复审通过后追加。
- 每条必须含完整 7 个字段（风险类别、触发条件、根因、解决步骤、验证方法、适用范围、首次解决记录）。
- 禁止写入未验证方案。
- 禁止删除已有条目。
