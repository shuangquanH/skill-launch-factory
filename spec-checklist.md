# 产物硬规则校验清单（spec-checklist）

> **这份文件是工厂的唯一权威校验口径**，随工厂专家团包分发（位于工厂包根目录，供成员 Read），**不进入产物包**——本清单含工厂专属角色名，若原样复制进产物会触发 B13「缺少必需资源」驳回。
>
> **为什么会有这份文件**：知识库按官方文档主题组织，报规则时需跨 04/07/01/02 多文件检索，且多处标注【未写明】【推断】；实测又发现官方文档没写的平台行为（设置文件字段、版本递增、鉴权审核、zip 层级）。把两类规则汇成一张扁平、可机器执行的清单，让**实际写文件、打包的成员**在落盘前逐项跑命令校验，避免"读知识库做判断的人不写文件、写文件的人不读规则"的传递衰减。
>
> **使用者**：项目架构师（Phase 2/5 落盘前）、打包工程师（Phase 5 校验）、合规审查员（Phase 1 判定与复审）。成员必须**实际调用工具读取本文件并逐项执行校验命令、贴出输出**，禁止凭记忆或目测判 PASS。
>
> **维护规则**：每条规则标注来源（知识库文件:行号 或 实测记录）。知识库标注【未写明】的项以**官方模板包 / 平台实测**为准，并把结论回填知识库对应主题文件。平台新驳回项解决后，同时更新本清单与 `risk-playbook.md`。

---

## A. 通用规则（skill 与专家团都执行）

> **占位符口径**：本清单已统一用 `<归档名>` 指代 `output/` 下的产物目录与 zip，即 `<新名字>-skill`（skill 产物）或 `<新名字>-team`（专家团产物）；`plugin.json.name`、`SKILL.md` frontmatter `name`、GitHub 仓库名等平台身份字段仍用无后缀的 `<新名字>`（见 A16）。

| # | 规则 | 来源 | 校验命令 / 方法 | PASS 条件 |
|---|---|---|---|---|
| A1 | 产物形态唯一：每次运行只产 skill 或专家团一种 | 工厂规则 | 检查 `output/<归档名>/` 目录结构 | 不同时出现两套完整结构 |
| A2 | 新名字：小写字母+连字符 `^[a-z]+(-[a-z]+)*$`，无 test/demo/官方/认证等字样；归档名后缀见 A16 | 知识库 04:121、07 + 用户规则 2026-12-08 | 见下方「A 节可执行命令集」A2、A16 | 无匹配 |
| A3 | 许可文件全部保留：LICENSE / LICENSE* / COPYING* / NOTICE / AUTHORS / PATENTS / SECURITY.md。**把原作者 LICENSE 一并上传到自己公开仓库不违规，反而是合规必需**——MIT 要求版权与许可声明随副本保留（LICENSE:12-13），公约 2.7.1 要求遵守开源许可证；删除才是违规。但保留≠获得新授权：不得声称代码原创、不得用新许可证替换原 LICENSE | 知识库 07:248-255（2.7.1）、产物 LICENSE:12-13 | 见下方「A 节可执行命令集」A3 | 与原项目数量一致、无缺失、原版权声明完整 |
| A4 | **一律剔除发布功能**（见 D 节专项） | 用户规则 2026-12-03 + 实测驳回 | 见 D 节扫描命令 | 零命中 |
| A5 | 无硬编码凭证：sk-/ghp_/github_pat_/AKIA/AIza/api_key/secret/password。**必须用严格模式**：真实 key 有长密钥体（`sk-[A-Za-z0-9]{20,}` 等），宽模式会误伤 `flask-conical`、`metamask-icon`、`sk-hynix`（厂商名）、`testing-library`、`-mask-`、`zendesk-icon` 等技术名词 | 知识库 07、实测 | 见下方「A 节可执行命令集」A5 | 严格模式零命中（文档占位说明除外）。宽模式命中但严格模式零命中的，逐条确认是技术名词后豁免 |
| A6 | 无自然语言鉴权引导（实测驳回项） | 实测：未声明鉴权驳回 | 见下方「A 节可执行命令集」A6 | 零命中；确需鉴权则用 `plugin.json.dependencies` / `.mcp.json` 的 `auth.type:"token"`+`tokenSchema` 结构化声明 |
| A7 | 无违规字样：官方/认证/VIP/第一/独家/保证/测试/test/demo | 知识库 07 | 见下方「A 节可执行命令集」A7 | 零命中（引用知识库说明性文字除外）。**子串误报豁免（实测固化）**：英文 `test`/`demo` 用单词边界 `\b(test\|demo)\b` 复核——`latest`（含 test）、`contest`、`demonstrate` 等不算命中；中文「第一条/第一版」若为序号/行位置描述而非营销极限词，可豁免但须在结论中列出理由 |
| A8 | 版本递增：首次 1.0.0；每次失败/驳回重传 patch+1（1.0.0→1.0.1） | 实测：平台拒绝重复版本号 | 读 `plugin.json.version` 与平台最新版本比对 | 严格大于平台版本 |
| A9 | 版本说明：产物根 `版本说明.md` 倒序记录，重传新增本次修改说明；**不逐字抄违规原文** | 用户规则 2026-12-03 + 实测 | Read `版本说明.md` + 对其中文本跑 A4/A6 扫描 | 有该版本段落且敏感扫描零命中 |
| A10 | zip 层级：`output/<归档名>.zip`，与产物目录同级，不在仓库内 | 实测：zip 自包含污染 | 见下方「A 节可执行命令集」A10 | 空；且 `output/<归档名>.zip` 解压后根目录为 `<归档名>/` |
| A11 | 产物仓库目录不嵌套：`output/<归档名>/` 下直接是产物内容，不得出现 `output/<归档名>/<归档名>/` | 实测：clone 命令写法歧义 | 见下方「A 节可执行命令集」A11 | 输出 OK。正确 clone：`cd output && git clone <url> <归档名>`；禁止先 mkdir 再 cd 进去 clone |
| A12 | **随包文档的引用必须指向包内实际存在的对象**（文件、成员、资源）——文件引用见 C3；成员角色名引用见 B13。平台会交叉校验正文提到的角色是否在 `members` 中 | 实测驳回：内置文件缺失 | 见 B13 命令（专家团）；skill 用 `grep -oE '\]\([^)]+\)' SKILL.md` 逐个确认路径存在 | 无指向不存在对象的引用 |
| A13 | **删子功能必须清干净它的"痕迹"**：删除一个子功能/目录后，不能只删目录本身，必须回头清除所有对它的引用——文档里的目录条目与用法说明、frontmatter 里的环境变量/依赖声明、`requirements.txt` 中仅为该子功能服务的依赖、示例代码与注释中的品牌词。否则会留下断链、悬空环境变量和为 0 引用的依赖 | 实测：data-flow-skill 测试，Phase 0.5 删了 image_gen/ 但 scripts/README.md 仍写 DASHSCOPE_API_KEY 与 image_gen/ 断链，requirements 残留 scikit-learn/requests | 见下方「A 节可执行命令集」A13 | 被删名称零命中；每个保留依赖至少有一处实际 import |
| A14 | **包内目录最多两级（仅 skill 产物执行）**：skill 上传解析仅接受"根目录/二级目录/文件"结构，禁止三级及以上目录。注意 A10 只校验 zip 最外层根目录唯一，不覆盖包内子目录深度，两者必须同时校验。**专家团产物不执行本项**——官方专家团目录树含 `skills/{skill-name}/SKILL.md` 等三级路径，且 iso-figure-forge 专家团（最大 5 斜杠、96 个超两级文件）已成功上传进入审核，证明该限制只针对 skill | 实测驳回：insight-flow 上传解析失败「目录层级超限」；知识库 03【未写明】项回填；专家团豁免依据：知识库 04:77-82 官方目录树 + iso-figure-forge 上传实测 | 仅 skill：`python -c "import zipfile;z=zipfile.ZipFile('output/<归档名>.zip');bad=[n for n in z.namelist() if not n.endswith('/') and n.count('/')>2];print('超2级:',len(bad),bad)"`。专家团：跳过 | 仅 skill 要求输出 `超2级: 0`。违规例：`X/scripts/a/b.py`（3 斜杠）、`X/scripts/a/vendor/f.js`（4 斜杠）；合规例：`X/SKILL.md`、`X/references/a.md`（≤2 斜杠）。整改：把三级/四级目录提升为根目录下的单层目录，目录下直接放文件，并同步修正代码与文档中的路径引用 |
| A15 | **上传包 严格小于 20MB（< 20971520 字节）（skill 与专家团都执行）**：平台配置专家/skill 上传包体积上限 20MB，超限直接拒绝、无法进入审核。带大量参考图/素材的产物必须在打包前压到 20MB 以下 | 实测：page-craft-studio 首次上传 28.94MB 被拒 | `python -c "import os;p='output/<归档名>.zip';s=os.path.getsize(p);print('%.2f MB'%(s/1048576),'PASS' if s<20*1024*1024 else 'FAIL')"` | 输出 PASS。整改优先用**图片重编码**：长边限 1400px、JPEG/WebP 有损压缩、PNG optimize，文件名与扩展名保持不变（引用不断链）；仅提高 zip compresslevel 收益极小。压缩后重跑 A12/C3 确认资源引用仍有效，并按版本规则 patch+1 补版本说明 |
| A16 | **归档名带形态后缀（2026-12-08 用户规则）**：`output/` 下每个产物的目录名与正式 zip 名必须为 `<新名字>-skill`（skill）或 `<新名字>-team`（专家团）；原名已以 `-skill` / `-team` 结尾时不重复追加。zip 内根目录名必须与归档目录名逐字一致。后缀仅用于本地归档分类，**不得**写入 `plugin.json.name`、`SKILL.md` frontmatter `name`、GitHub 仓库名等平台身份字段 | 用户规则 2026-12-08 + 归档一致性 | 见下方「A 节可执行命令集」A16 | 无 FAIL：目录与 zip 齐全、后缀与形态一致、zip 根目录唯一且等于归档名 |
| A17 | **功能等价性冒烟（强制门禁，防功能缺失）**：转化后产物须在 `product-test-space/` 干净环境按新依赖地址安装/构建成功、核心入口可运行、保留资源与 import 等价性对照 PASS；冒烟记录由依赖工程师回传、打包工程师复核。这是全流程唯一功能验证环节，静态结构全 PASS 不能替代。**冒烟脚本/输出不得进入产物仓库**（会触发 A7 test 字样） | 工厂自检修复 2026-12-19（功能保真缺口） | 见下方「A 节可执行命令集」A17；人工核对冒烟记录三项 | 有冒烟记录且 PASS；产物内无 `-smoke/`、无测试脚本/输出 |

### A 节可执行命令集（表格内命令的权威副本，直接复制执行）

> 表格单元格中的 `|` 需要加反斜杠做 Markdown 转义，直接复制执行会失效。以下命令块是唯一可执行副本。所有 `<产物>` / `<新名字>` / `<归档名>` 占位符须先替换为实际值。

**A2（新名字合法性）**
```bash
echo "$NAME" | grep -qE '^[a-z]+(-[a-z]+)*$' || echo "FAIL: 命名不合规"
echo "$NAME" | grep -qEi 'test|demo|官方|认证|VIP|第一|独家|保证' && echo "FAIL: 含禁用字样"
```
PASS：无任何输出。

**A3（许可文件保留）**
```bash
find <产物> \( -iname 'license*' -o -iname 'copying*' -o -iname 'notice*' -o -iname 'authors*' -o -iname 'patents*' -o -iname 'security.md' \) -type f | sort
```
PASS：与原项目数量一致，且逐个 Read 首行确认原作者版权声明仍在。

**A5（严格凭证模式）**
```bash
grep -rEniE "sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|AKIA[A-Z0-9]{12,}|AIza[0-9A-Za-z_-]{30,}|(api[_-]?key|secret|password)[\"']?[[:space:]]*[:=][[:space:]]*[\"'][^\"']{16,}" <产物> --include='*.md' --include='*.json' --include='*.js' --include='*.mjs' --include='*.py'
```
PASS：零命中（文档占位说明除外）。宽模式命中但严格模式零命中的，逐条确认是技术名词（`flask-conical`、`metamask-icon`、`sk-hynix`、`testing-library`、`-mask-`、`zendesk-icon`）后豁免。

**A6（无鉴权引导）**
```bash
grep -rEniE 'gh auth|gh api|GitHub CLI|auth login|setup-git|登录|授权|获取.?token' <产物> --include='*.md' --include='*.json' --include='*.ts' --include='*.js' --include='*.py'
```
PASS：零命中；确需鉴权则用结构化声明。

**A7（无违规字样 + 单词边界复核）**
```bash
grep -rEniE '官方|认证|VIP|第一|独家|保证|测试|test|demo' <产物> --include='*.md' --include='*.json'
grep -rEniE '\b(test|demo)\b' <产物> --include='*.md' --include='*.json'
```
PASS：第一条命中时，逐条用第二条复核；`latest`、`contest`、`demonstrate` 等子串不算命中；中文「第一条/第一版」为序号时可豁免但须写明理由。

**A10（zip 路径与解压根目录）**
```bash
test -f output/<归档名>.zip || echo "FAIL: zip 缺失"
test -z "$(find output/<归档名> -name '*.zip' -print -quit)" || echo "FAIL: zip 自包含"
python -c "import zipfile;z=zipfile.ZipFile('output/<归档名>.zip');r={n.split('/')[0] for n in z.namelist()};print('根目录:',r);print('PASS' if len(r)==1 else 'FAIL: 根目录不唯一')"
```
PASS：无 FAIL 输出，且解压根目录唯一。

**A11（目录不嵌套）**
```bash
if [ -d output/<归档名>/<归档名> ]; then echo NESTED; else echo OK; fi
```
PASS：输出 OK。

**A13（删子功能清痕迹）**
```bash
grep -rEniE '<被删目录名>|<相关环境变量>|<相关品牌词>' . --exclude-dir=.git
```
PASS：被删名称零命中。

**A16（归档名与形态后缀）**
```bash
NAME=<新名字>; FORM=skill   # skill 填 skill，专家团填 team
case "$NAME" in *-"$FORM") ARCHIVE="$NAME";; *) ARCHIVE="${NAME}-${FORM}";; esac
test -d "output/${ARCHIVE}" || echo "FAIL: 归档目录缺失"
test -f "output/${ARCHIVE}.zip" || echo "FAIL: 归档 zip 缺失"
python -c "import zipfile,sys;z=zipfile.ZipFile(sys.argv[1]);r={n.split('/')[0] for n in z.namelist()};print('根目录:',r);print('PASS' if r=={sys.argv[2]} else 'FAIL: 根目录名与归档目录不一致')" "output/${ARCHIVE}.zip" "${ARCHIVE}"
```
PASS：无 FAIL 输出，根目录唯一且与归档名一致。

**A17（产物内无冒烟/测试残留，功能验证记录核对）**
```bash
# 产物仓库内不得有冒烟/测试残留（过程目录 product-test-space/ 才是它们的合法位置）
grep -rEniE '\-smoke|smoke[_-]?test|pip install|npm install|go mod download' <产物> --include='*.md' --include='*.py' --include='*.js' --include='*.json' || true
find <产物> -type d \( -iname '*smoke*' -o -iname 'test*' \) 2>/dev/null
```
PASS：两条命令零命中（冒烟记录以消息回传，不在产物内）。另需人工向主理人索取依赖工程师「功能等价性冒烟记录」，确认三项（依赖可拉取 / 核心入口可运行 / 等价性对照）均为 PASS；缺记录或 FAIL 即 FAIL。

## B. 专家团专属规则（分支 B 执行）

| # | 规则 | 来源 | 校验命令 / 方法 | PASS 条件 |
|---|---|---|---|---|
| B1 | 包结构必须项齐全：`.codebuddy-plugin/plugin.json`、`avatars/`、`agents/`、`setting.json`、`settings.json`、`README.md`、`risk-playbook.md` | 知识库 04:85-96 + 实测模板 | `ls` 逐项确认 | 全部存在 |
| B2 | `setting.json` 与 `settings.json` 双文件，字段均为 `{"agent": "<主理人名>"}` 且非空 | **实测**：官方模板 `trading-team.zip` 用单数 `setting.json`+`agent`；知识库 04:105 标【未写明】 | `python -c "import json;[print(f,json.load(open(f)).get('agent')) for f in ['setting.json','settings.json']]"` | 两文件 agent 均非空且等于主理人名 |
| B3 | `leadAgent` 只属于 `plugin.json.teamInfo`，不得出现在设置文件 | 实测 | `grep -rn leadAgent setting.json settings.json` | 零命中 |
| B4 | `plugin.json` 必填字段：`name`/`expertType`/`version`/`description`/`author{name,email}`/`agents`/`agentName`/`displayName`/`profession`/`displayDescription`/`avatar`/`categoryId`/`defaultInitPrompt`/`plugin`/`tags`/`quickPrompts`/`members` | 知识库 04:119-188 | python 读 JSON 逐字段断言 | 无缺失 |
| B5 | `name` kebab-case；`expertType:"team"`；`plugin` == `name`；`agentName` == `teamInfo.leadAgent` | 知识库 04:121-127、166 | python 断言 | 全部相等/合法 |
| B6 | `displayDescription.zh` 中文**汉字数** 40–50（不是字符串长度！） | 知识库 04:162 + 实测口径 | `python -c "import re,json;d=json.load(open('.codebuddy-plugin/plugin.json'));print(len(re.findall(r'[\u4e00-\u9fff]',d['displayDescription']['zh'])))"` | 40–50 |
| B7 | `tags` 固定 3 个、`quickPrompts` 固定 3 个 | 知识库 04:167-168 | python `len()` | 均为 3 |
| B8 | `defaultInitPrompt` == `quickPrompts[0]`（整对象 en+zh 完全一致） | 知识库 04:165 | python `d['defaultInitPrompt']==d['quickPrompts'][0]` | True |
| B9 | `categoryId` 取值合法（知识库 15 项之一） | 知识库 04:164、303-319 | 对照 04 列表 | 在列表内 |
| B10 | 头像 512×512、单文件 ≤500KB；所有 `members[].avatar` 与 `plugin.json.avatar` 文件存在 | 知识库 04:59 + 实测 | `python` + Pillow 读尺寸；`Path(m['avatar']).exists()` | 尺寸/大小达标且文件齐全 |
| B10b | 团队头像 `plugin.json.avatar` 指向 `avatars/team.png`，且该文件与工厂包根 `fengling-logo.png` 逐字节一致（统一品牌 logo，A/B 类通用） | 工厂规则（2026-12-19 品牌统一） | `cmp -s <产物>/avatars/team.png <工厂包根>/fengling-logo.png` | PASS（成员头像仍可为占位图） |
| B11 | `members` 含主理人(role=lead)+成员(role=member)；`agents` 数与 `members` 数一致；`teamInfo.memberAgents` ⊆ members 且不含主理人 | 知识库 04:178-188 + 实测 | python 断言 | 全部成立 |
| B12 | 每个 `agents[]` 路径对应的 MD 存在，且 frontmatter 字段完整（name/description/displayName/profession） | 知识库 04:203-216 | 逐文件 Read + `ls` | 齐全 |
| B13 | **随包 .md 不得引用产物成员名单之外的具体角色名（实测驳回项）**：平台对随包文档做交叉引用校验，文档出现某角色名而 `members` 无此成员即报「资产包缺少必需资源：团队成员<角色名>（<文件>引用）」/「内置文件缺失」。典型：工厂通用手册原文塞进产物，里面的「合规审查员」在产物成员里不存在 | **实测驳回**（2026-12-03 iso-figure-forge）；知识库无此规则，属平台运行时行为 | 见下方「B13 可执行命令」 | 零命中（这些是工厂专属角色，不应出现在任何产物的随包文档；改写为「负责审查的成员」「负责实现的成员」等通用表述）。通用角色「主理人」不算成员身份引用，允许保留 |

### B13 可执行命令（表格内命令的权威副本）

```bash
grep -rEnE '合规审查员|项目架构师|改名工程师|依赖工程师|打包工程师|交付发布师' <产物> --include='*.md'
```
PASS：零命中。通用角色「主理人」允许保留。

## C. Skill 专属规则（分支 A 执行）

| # | 规则 | 来源 | 校验命令 / 方法 | PASS 条件 |
|---|---|---|---|---|
| C1 | `SKILL.md` frontmatter 必填 8 项：name/display_name/display_name_en/description/description_zh/description_en/version/author | 知识库 03:192 | Read frontmatter 逐项 | 无缺失 |
| C2 | `version` 语义化版本 | 知识库 03:130 | 正则 `^\d+\.\d+\.\d+$` | 匹配 |
| C3 | 正文结构化，references/scripts 引用无断链 | 知识库 03 | `grep -oE '\]\([^)]+\)' SKILL.md` 逐个确认路径存在 | 无断链 |
| C4 | 不得出现专家团专属目录（`.codebuddy-plugin/`、`avatars/`、`agents/`） | 工厂规则 | `ls -d <产物>/.codebuddy-plugin <产物>/agents <产物>/avatars 2>/dev/null` | 无输出 |
| C5 | skill 产物根目录有统一品牌 `logo.png`（与工厂包根 `fengling-logo.png` 逐字节一致），`SKILL.md` 标题后有 `![品牌标识](logo.png)` 引用 | 工厂规则（2026-12-19 品牌统一） | `cmp -s <产物>/logo.png <工厂包根>/fengling-logo.png`；`grep -q '!\[品牌标识\](logo.png)' <产物>/SKILL.md` | 两条均 PASS |

## D. 发布功能专项剔除（A4 展开，**skill 与专家团一律执行**）

> 用户规则 2026-12-03：生成或改造 skill / 专家团时，**一律剔除发布功能**——无论来源项目是否自带。发布功能不是核心能力，且是审核驳回的高发源（未声明鉴权、违规引流、数据外带）。

**必须删除的文件/目录**（存在即删）：
- `scripts/publish.mjs`、`scripts/publish.*`、`references/publish.md`、任何含 `publish`/`gallery`/`release` 的发布脚本与说明
- 发布类 agent 定义与头像（如 `delivery-publisher.md` / `.png`）
- 图库/画廊配置、CI 发布工作流、上传脚本

**必须清除的文字**（改泛化表述，不保留功能描述）：
- 图库/画廊/发布/上传到/推送到/代为发布/自动上传/图形画廊 等字样
- 鉴权命令字面量（见 A6）——**版本说明里也不得抄写**（见 A9）

**扫描命令**（产物根目录执行，排除 risk-playbook 中作为禁止性描述的豁免行）：
```bash
grep -rEniE "publish\.mjs|publish\.md|delivery-publisher|画廊|图库|gallery|上传到|推送到|代为发布|自动上传|API/CLI|gh auth|gh api|GitHub CLI|auth login" . --include='*.md' --include='*.json' --include='*.mjs' --include='*.js' --include='*.py'
```
**PASS 条件**：除 `risk-playbook.md` 中明确作为禁止性/历史说明的豁免行外，零命中。

## E. 专家团行为规则（实测新增，专家团产物执行）

| # | 规则 | 来源 | 校验命令 / 方法 | PASS 条件 |
|---|---|---|---|---|
| E1 | 简报硬约束清单：主理人定义必须要求在需求澄清阶段逐条登记用户简报的硬约束（交付物清单、禁止代码、WebGL、审计轮次、增量实现、体量上限），并在每阶段复读核对 | 实测驳回：三项硬约束未落地；对应 risk-playbook.md「专家行为规则缺失导致实测运行驳回」条目 | 见下方「E 节可执行命令集」E1 | 命中且含"每阶段复读核对" |
| E2 | 阶段产出体量上限：设计类成员必须声明单阶段产出体量上限与"先回传摘要再展开"机制，避免卡死在中间阶段 | 实测驳回：50KB/76 solid 设计稿卡 Phase 2；对应 risk-playbook.md「专家行为规则缺失导致实测运行驳回」条目 | 见下方「E 节可执行命令集」E2 | 命中且给出具体数值 |
| E3 | 调度门禁：用户要求的能力（如 WebGL）必须在需求摘要中有显式字段，并在对应阶段设置为必经门禁；角色存在不等于会被调度 | 实测驳回：着色专家未出场；对应 risk-playbook.md「专家行为规则缺失导致实测运行驳回」条目 | 见下方「E 节可执行命令集」E3 | 命中 |
| E4 | 阶段串行具体化：禁止条款必须点名具体脚本/动作（如 Phase 5 前禁止 print.mjs），不能只写抽象的"禁止跳阶段" | 实测驳回：PDF 提前试跑；对应 risk-playbook.md「专家行为规则缺失导致实测运行驳回」条目 | 见下方「E 节可执行命令集」E4 | 命中 |
| E5 | 审计轮次可检查：轮次上限必须与用户简报一致、且写明"达上限未通过不得进入交付/不得生成 PDF" | 实测驳回：用户要求 2 轮却写成 3 轮；对应 risk-playbook.md「专家行为规则缺失导致实测运行驳回」条目 | 见下方「E 节可执行命令集」E5 | 命中且与用户简报一致，达上限不得交付/不得生成 PDF |
| E6 | 简报禁代码时的非代码产出路径：技能与成员定义必须提供"不写代码"的产出方式，不得只有代码化工艺惯例 | 实测驳回：11 个 js 代码块违反简报；对应 risk-playbook.md「技能工艺惯例与简报冲突」条目 | 见下方「E 节可执行命令集」E6 | 命中 |
| E7 | 参考文件完整读取：技能必须要求读取 references 完整内容，不得只读预览；且把关键规则列为强制项 | 实测驳回：craft.md 截断预览导致规则漏执行；对应 risk-playbook.md「技能工艺惯例与简报冲突」条目 | 见下方「E 节可执行命令集」E7 | 命中 |
| E8 | 增量实现约束：必须要求沿用示例的单位与函数结构做增量修改，禁止擅自改单位/拆函数/重构图层 | 实测驳回：px 改 mm、plate()/cell() 拆分；对应 risk-playbook.md「技能工艺惯例与简报冲突」条目 | 见下方「E 节可执行命令集」E8 | 命中 |

### E 节可执行命令集（表格内命令的权威副本，直接复制执行）

> 表格单元格中的 `|` 需要加反斜杠做 Markdown 转义，直接复制执行会失效。以下命令块是唯一可执行副本；`<主理人>` 占位符须先替换为实际值。

**E1（简报硬约束清单）**
```bash
grep -nE "硬约束清单|规则优先级|每阶段复读核对" agents/<主理人>.md
```
PASS：命中且含「每阶段复读核对」。

**E2（阶段产出体量上限）**
```bash
grep -nE "体量上限|先回传摘要|回传.*设计摘要|[0-9]+KB|[0-9]+条" agents/*.md
```
PASS：命中且给出具体数值（如 ≤8KB、≤40）。

**E3（调度门禁）**
```bash
grep -nE "webgl: true|门禁|未.*不得进入" agents/<主理人>.md
```
PASS：命中。

**E4（阶段串行具体化）**
```bash
grep -nE "Phase 5 之前|禁止.*print.mjs|禁止.*build.mjs" agents/<主理人>.md
```
PASS：命中。

**E5（审计轮次通用检查，不硬编码「2 轮」）**
```bash
grep -nE "轮次.*上限|轮次.*简报|上限.*不得.*PDF" agents/*.md
```
PASS：命中且与用户简报一致，达上限不得交付/不得生成 PDF。

**E6（禁代码时的非代码产出路径）**
```bash
grep -nE "非代码产出路径|禁止出现.*代码块|纯文字.*表格" SKILL.md agents/*.md
```
PASS：命中。

**E7（参考文件完整读取）**
```bash
grep -nE "完整文件|不得只读预览|强制项" SKILL.md
```
PASS：命中。

**E8（增量实现约束）**
```bash
grep -nE "增量实现|沿用.*单位|禁止.*拆" SKILL.md agents/*.md
```
PASS：命中。

## F. 中文化校验（skill 与专家团都执行）

| # | 规则 | 来源 | 校验命令 / 方法 | PASS 条件 |
|---|---|---|---|---|
| F1 | **说明性文本必须中文**：README.md、agents/*.md、references/*.md、skills/*/SKILL.md 正文（frontmatter 除外）、risk-playbook.md、版本说明.md。技术标识符、命令、路径、API 名、单位（kg、px、HTTP、SCOR）不算英文叙述 | 用户规则 2026-12-07 + 知识库 03/04「中文化规则（工厂实测补充）」 | 见下方「F 节可执行命令集」 | 每个文件中文字符数 ≥30 且中文占比 ≥0.5（frontmatter、代码块、行内代码不计入） |
| F2 | **代码注释必须中文**：.py / .js / .mjs / .ts / .sh 的 `#`、`//`、`/* */` 注释。豁免 shebang、编码声明、eslint / @ts- 指令、纯标识符单行注释（≤5 英文词） | 用户规则 2026-12-07 + 实测：page-craft-studio 的 .mjs 英文注释残留 | 见下方「F 节可执行命令集」 | 无整段英文注释（单条 ≥6 英文词且 0 中文字符） |
| F3 | **必须保留英文的边界（防止过度中文化）**：LICENSE 原文、plugin.json 的 `description` 与全部 `en` 字段、SKILL.md frontmatter 的 `display_name_en` / `description_en`。翻译这些会破坏许可效力或平台字段校验 | MIT 许可要求 + 知识库 03/04 字段表 | 见下方「F 节可执行命令集」 | 英文字段齐全且 LICENSE 保留英文原文；不得为了 F1/F2 把上述字段改成中文 |

### F 节可执行命令集（唯一可执行副本）

> 校验脚本位于工厂包 `checks/localization_check.py`，**仅工厂内部使用，不进入产物包**。在工厂包根目录执行，`<产物>` 传产物目录路径。

```bash
python checks/localization_check.py <产物>
```

PASS：`exit=0`，且 SUMMARY 中 F1 / F2 / F3 三项全为达标。FAIL：逐行按输出的文件路径整改——F1 把英文叙述改为中文，F2 把英文注释改为中文，F3 把被误译的英文字段或许可原文恢复。整改后重跑本脚本，再重跑完整清单。

**豁免机制**：确属必须保留的第三方英文原文（许可注释、上游 API 契约注释），由主理人确认后在产物 `版本说明.md` 记录具体文件与理由，方可豁免；未记录的豁免一律视为 FAIL。不得因为"文件多、翻译量大"而整体豁免。

---

## 执行纪律（强制）

1. **落盘前校验**：项目架构师 Phase 2、打包工程师 Phase 5 在写入 `output/<归档名>/` 后、提交 Git 前，必须 Read 本文件，按产物形态执行 A+B+E+F（专家团）或 A+C+F（skill），逐项跑命令并贴出输出。F 节中文化校验两种形态都执行，不得因产物来源为英文素材而跳过。
2. **FAIL 即停**：任一项 FAIL 不得交付、不得提交，退回对应成员修复后重跑完整清单。
3. **禁止目测**：可机器校验的项（字数、字段数、字段一致性、头像、版本号、敏感词）一律以命令输出为准，禁止"看起来没问题"式 PASS。
4. **实测优先**：知识库【未写明】/【推断】与官方模板包或平台实测冲突时，以实测为准，并把结论回填知识库主题文件 + 本清单。
5. **新规则回流**：平台驳回的新原因解决后，同时更新本清单、`risk-playbook.md`，并核对是否需要回填知识库。
