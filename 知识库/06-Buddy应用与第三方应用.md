# 06 Buddy 应用与第三方应用知识库

## 来源页面列表

| 来源 | 本地原文 | 说明 |
| --- | --- | --- |
| https://open.workbuddy.cn/docs/buddy-app | 本目录 `docs_raw/buddy-app.txt`（171 行） | Buddy 应用定位、六大维度、5 个配置模块、设计规范、发布流程、企业单管理 |
| https://open.workbuddy.cn/docs/third-party-app | 本目录 `docs_raw/third-party-app.txt`（1665 行） | 硬件接入与积分兑换、OAuth 2.1、7 个 Scope、分享能力、PC/iOS/Android/鸿蒙 SDK、密钥与签名、隐私合规、未成年人条款 |
| https://open.workbuddy.cn/docs/openapi | 本目录 `docs_raw/openapi.txt`（696 行） | Open API 七类接口、认证授权、本地助理、云端任务、ACP、会话产物、兑换码核销、错误码 |

> 标注：【官方明写】=底稿明确；【未写明】=底稿未给出；【推断】=基于底稿推导。引用 `[文件名:行号]` 指本目录 `docs_raw/` 底稿行号。

---

# 第一部分 Buddy 应用

## 1. 定位与核心概念

【官方明写】Buddy 应用是垂直行业的 AI Harness —— 伙伴无需从零构建 AI 产品，而是通过 Buddy 应用这层 Harness 封装，将自身行业 know-how 整合进 WorkBuddy 的 AI 底座；最终用户打开即获得专属于该行业的完整 AI 工作台 `[buddy-app.txt:6]`。

| 关键词 | 说明 |
| --- | --- |
| 行业 Harness | 伙伴不造产品，造配置；WorkBuddy 提供产品框架与 AI 底座 |
| 开箱即用 | 用户无需学习，打开即进入行业专属工作台 |
| 场景优先 | 价值不在于堆叠能力清单，而在于将高频场景做深做顺 |

（来源 `[buddy-app.txt:8-11]`）

## 2. 六大自定义维度

【官方明写】伙伴可通过以下六个维度，将垂直行业的完整能力装入 Buddy 应用 `[buddy-app.txt:12-47]`：

| # | 维度 | 内容 | 示例 |
| --- | --- | --- | --- |
| 1 | 工作模式 | 定义垂直场景的 System Prompt 与内置工具，让 AI 进入对话时即具备行业专业性；设定 AI 角色、行业术语规范、输出结构要求；预绑定场景专属工具或流程 | 「投研模式」自带金融术语规范与研报结构要求；「法务模式」内嵌合规检查流程 |
| 2 | 场景胶囊 | 围绕垂直场景自定义用户进入后的推荐内容，用户不再面对空白输入框，而是看到"你可能需要做的事"；输入框上方的快捷提示词模板；可绑定专家 / Skill / 连接器 / 案例，一键启动 | 金融用户看到「生成晨报」「分析个股」；教育用户看到「备课助手」「试卷生成」 |
| 3 | 模型配置 | 定义可用模型列表与展示排序；从平台模型池勾选（如 DeepSeek-R1、混元、Gemini、GLM 等）；拖动调整展示顺序并指定默认模型 | 金融场景优先推理能力强的模型；内容创作场景优先生成质量高的模型 |
| 4 | 垂直行业市场 | 自定义应用内的能力市场，决定用户可发现和使用哪些生态资产：Skill（技能）、专家、连接器、灵感案例；能力可自建，也可直接引用 WorkBuddy 生态已有模块 | — |
| 5 | 内嵌已有功能 | 通过 MCP Apps 将已有服务按 MCP 协议接入 AI 对话流；不要求伙伴推倒重来，让 AI 长在已有系统之上 | — |
| 6 | WorkBuddy 基础能力 | 由 WorkBuddy 团队持续投入建设，伙伴无需重复造轮子，开箱即用：多 Agent 协同运行、上下文压缩工程、记忆工程、工具调用编排、安全与权限管控 | — |

【标注】第 6 项「WorkBuddy 基础能力」在原文中位于「六大自定义维度」标题下，但内容是平台提供而非伙伴自定义——属原文结构如此，按六项列出。

## 3. 五个配置模块

【官方明写】Buddy 应用通过 WorkBuddy 开放平台配置，采用「左侧模块导航 + 右侧表单」单页布局，共 **5 个配置模块** `[buddy-app.txt:49]`。

配置规则 `[buddy-app.txt:51-53]`：
- 允许跳步骤：模块之间可自由切换编辑，不强制按顺序完成；
- 本地可预览：支持导出配置 JSON 文件在本地环境测试验证。

| 模块 | 配置项 / 板块 | 要点 |
| --- | --- | --- |
| **模块 1：创建应用** | 应用 ID（系统自动生成，不可修改）、应用头像（建议 **256×256**）、应用名称、应用简介、授权列表（OAuth 授权项）、授权回调 URL、可信 Origin（域名白名单） | 创建后生成 `Client ID` 和 `Client Secret`；**Client Secret 仅此一次完整展示，关闭后无法再次查看** `[buddy-app.txt:56-64]` |
| **模块 2：首页配置** | 首页标题（Slogan）、场景胶囊、工作模式（建议配置 **3–5 个**，每个模式对应不同 System Prompt）、内置连接器（可选） | 决定用户进入应用后的第一印象与使用动线 `[buddy-app.txt:65-71]` |
| **模块 3：市场配置** | 专家（可设分类标签，专家团可选开启）、技能、连接器、精选场景（可选开启，市场页推荐位，关联专家或专家团） | 决定应用内能力市场展示哪些生态资产 `[buddy-app.txt:72-78]` |
| **模块 4：其他配置** | ① 输入框占位符（未输入时提示文案，需支持中英文两种文案）；② 模型勾选（从模型池选择）、排序调整、默认模型（指定一个默认选中） | `[buddy-app.txt:79-86]` |
| **模块 5：预览调试** | 通过预览链接下载对应版本 WorkBuddy 端，通过链接打开预览态查看是否符合配置需求 | 提交审核之前进行 `[buddy-app.txt:87-88]` |

【文档内部不一致】工作模式数量口径冲突：模块 2 写「建议配置 **3–5 个**」`[buddy-app.txt:70]`；最佳实践写「精简工作模式：建议 **2–4 个**」`[buddy-app.txt:107]`。两处均为建议值，实际配置可落在 3–4 个的交集区间。

## 4. 设计规范

【官方明写】`[buddy-app.txt:89-96]`：

| 资源 | 规范 |
| --- | --- |
| 应用 icon | 尺寸 **16px×16px**，线宽 **1.2px**，有断口，圆角平滑 **100%**，风格需与示例 icon 保持一致 |
| 专家页精选场景背景图（模块 3，支持两套背景图） | 图片尺寸 **792px×240px**，结构为「纯色图 + 右侧插图」，需提供日间/夜间 **2 套**资源，建议使用已有示例颜色，风格与示例保持一致 |

参考资源包：`设计规范配图-buddy应用.zip`。

## 5. 审核发布链路

【官方明写】发布流程 `[buddy-app.txt:97-104]`：

```
创建应用 → 填写基础信息 → 创建审核通过 → 分模块配置 → 预览调试 → 提交审核 → 发布上线
```

| 关键节点 | 说明 |
| --- | --- |
| 创建审核 | 首次提交应用基础信息后需通过平台审核，审核通过后进入「草稿」状态 |
| 草稿态编辑 | 审核通过后可继续编辑各配置模块，不限顺序 |
| 预览调试 | 正式提交前请务必进行本地测试，确保功能完整 |
| 配置审核 | 配置完成后提交审核，审核通过即发布上线 |
| 后续更新 | 已发布应用如需变更，修改后需重新提交审核 |

最佳实践建议 `[buddy-app.txt:105-110]`：先梳理目标用户 **Top 3–5** 高频场景；工作模式建议 2–4 个；通过 iframe 或 MCP Apps 集成现有业务系统；先发布最小可用版本再迭代；每次退出配置前导出配置文件，下次进入时导入还原（当前配置项较多）。

## 6. 企业单管理（企业授权分发）

【官方明写】企业单管理用于将已发布的 Buddy 应用授权给指定企业使用：开发者在开放平台创建企业单并生成授权链接，发送给企业管理员完成确认授权后，应用自动出现在该企业管理后台，由管理员分配给员工使用 `[buddy-app.txt:111-113]`。

核心概念 `[buddy-app.txt:114-120]`：

| 概念 | 说明 |
| --- | --- |
| 指定企业 | 特指已购买企业版 WorkBuddy，并有对应管理员操作企业版管理后台的企业 |
| 企业管理员 | 在企业版管理后台可管理企业人员；后台地址 `www.workbuddy.cn/admin` |
| 企业单 | 授权凭据，标识一个 Buddy 应用对一个企业的授权关系；单号由系统生成（示例 `EO-6050u1gow7bp`） |
| 授权模式 | 全员制 — 企业全员可见；席位制 — 由管理员按席位分配 |
| 授权链接 | 授权动作入口，**长期有效，一次性使用** |

**前置条件** `[buddy-app.txt:121-129]`：
- Buddy 应用已上架，分发范围已勾选「发布到企业」；
- 已发布状态可点击设置按钮修改发布范围；未发布状态可点击发布按钮选择发布范围；
- 需向对应企业员工获取：企业 ID、企业名称、企业联系人姓名与手机号、商定的授权模式与授权时长。

**3.1 创建企业单字段** `[buddy-app.txt:131-143]`：

| 字段 | 必填 | 说明 |
| --- | --- | --- |
| 企业 ID | 是 | 企业唯一标识 |
| 企业名称 | 是 | 需与企业 ID 匹配（不匹配时页面即时提示） |
| 授权模式 | 是 | 全员制 / 席位制 |
| 席位数量 | 席位制必填 | 管理员可分配的员工上限 |
| 授权时长 | 是 | **3 个月 / 半年 / 1 年** |
| 企业联系人姓名 | 是 | 将同步至授权中间页 |
| 企业联系人手机号 | 是 | 将同步至授权中间页 |

> 原文：「当前同一 Buddy 应用暂且支持发企业单给同一企业一次。若目标企业已存在过企业单，则无法再次创建新单，初期还请谨慎创建，后续会考虑放开。」`[buddy-app.txt:133]`

**3.2 授权链接特性** `[buddy-app.txt:144-150]`：
- 长期有效，**不设过期时间**；
- **一次性使用**，管理员确认后自动失效；
- 与企业 ID 绑定，仅目标企业管理员可授权；
- 开发者手动取消企业单时，链接同步失效。

**3.3 管理员授权两步**：中间页（展示企业单信息与授权范围，点击「前往企业版授权」）→ 确认页（在企业版 admin 后台登录并点击「确认授权」）。确认后企业单变更为「已生效」，应用自动出现在该企业管理后台，开发者同步收到站内消息通知 `[buddy-app.txt:151-156]`。

**3.4 企业单状态与生命周期** `[buddy-app.txt:157-170]`：

| 状态 | 触发方式 | 可执行操作 |
| --- | --- | --- |
| 待确认授权 | 创建成功 | 取消企业单 |
| 已生效 | 管理员确认授权 | 提前终止 |
| 待确认终止 | 开发者发起终止 | — |
| 已终止 | 管理员确认终止 或 到期停止 | — |
| 已取消 | 开发者主动取消 | — |

- 取消企业单：仅「待确认授权」状态可操作，二次确认后变更为「已取消」，授权链接同步失效；
- 提前终止：仅「已生效」状态可操作，终止原因**必选**、补充说明可选（支持上传截图），提交后生成终止确认链接发送给管理员，确认后即时变更为「已终止」，应用从企业管理后台移除；**终止申请提交后不可撤回**，终止链接规则与授权链接一致；
- 到期处理：授权到期当天企业单自动变更为「已终止」，应用从企业管理后台移除，双方均收到通知。

> 原文：「当前版本支持的最长授权时长为 1 年。」`[buddy-app.txt:172]`

---

# 第二部分 第三方应用（硬件接入、积分兑换、分享能力）

## 7. 平台概述与应用类型

【官方明写】WorkBuddy 开放平台基于 **OAuth 2.1** 规范进行用户身份验证和获取用户授权，同时提供基于 HTTPS 的 Open API；第三方应用访问用户数据前需显式征求授权，用户授权后平台按 OAuth 规范派发第三方票据 `[third-party-app.txt:8-9]`。

| 应用类型 | 说明 | 可申请权限 |
| --- | --- | --- |
| 硬件接入 | 面向硬件设备厂商与合作伙伴（如智能眼镜、车机），取得用户授权后可调用本地助理对话、云端任务、会话产物等 Open API | 全部权限（按业务需要申请） |
| 积分兑换 | 面向开发者和合作伙伴，通过卡券或兑换码为用户兑换 WorkBuddy 积分（credits），适用于积分发放场景 | 部分权限（如积分与权益类） |

（来源 `[third-party-app.txt:16-20]`）

术语角色：`Resource Owner`（WorkBuddy 用户）、`Third Application`（常规第三方应用）、`WorkBuddy`（代表用户执行任务、发起工具调用的智能体运行环境）、`Open Platform`（负责应用注册、授权确认、令牌签发、Scope 管理和审计）`[third-party-app.txt:21-26]`。

接入流程 `[third-party-app.txt:27-36]`：步骤一创建应用并完成配置（一次性填写基本信息、权限管理信息、回调地址配置，提交审核）；步骤二从用户授权到调用接口（三方应用发起用户授权 → 应用服务端换取访问凭证 → 调用 Open API）。

## 8. 应用配置、状态与凭据

硬件接入配置路径：登录开放平台 → 「硬件接入」→ 填写基本信息 → 配置权限管理信息 → 配置 OAuth 回调地址 → 提交审核 `[third-party-app.txt:41-47]`。
积分兑换配置路径：登录开放平台 → 「其他 > 积分兑换」→ 填写基本信息 → 配置权限管理信息（**仅开放积分与权益类 Scope**）→ 配置 OAuth 回调地址 → 提交审核 `[third-party-app.txt:51-57]`。

应用状态 `[third-party-app.txt:58-63]`：审核中 / 已启用 / 已驳回。

> 原文：「应用创建后进入审核状态，平台生成 client_id 和 client_secret。client_secret 仅在应用创建成功后明文展示一次，请妥善保管 client_secret，不要在前端或客户端代码中暴露。如有遗失，请联系平台处理。」`[third-party-app.txt:63]`

## 9. OAuth 2.1 认证授权

【官方明写】应用审核通过并启用后，引导用户完成 OAuth 2.1 授权以获取 `access_token`，涉及 `GET /authorize`（请求用户授权）与 `POST /token`（换取/刷新 Token）`[third-party-app.txt:64-66]`；详见 Open API「认证授权 API」章节（本文第 18 节）。

### 9.1 Token 类型与有效期（重要口径冲突）

【官方明写】`third-party-app.txt` 口径 `[third-party-app.txt:67-70]`：

| Token 类型 | 用途 | 有效期 | 备注 |
| --- | --- | --- | --- |
| `access_token` | 调用 Open API 的凭证 | **24 小时** | 通过「换取访问凭证」获取；过期后需重新获取 |
| `refresh_token` | 刷新 `access_token` | **60 天** | 需安全存储在服务端，不得暴露在前端或客户端代码中 |

> 原文：「access_token … 24 小时」`[third-party-app.txt:69]`；「refresh_token … 60 天」`[third-party-app.txt:70]`

【官方明写】`openapi.txt` 口径：换取/刷新 Token 响应体中 `expires_in: 3600`（**单位：秒 = 1 小时**）`[openapi.txt:61,96,103]`。

【文档内部不一致】**access_token 有效期存在两处冲突**：`third-party-app.txt:69` 写 **24 小时**；`openapi.txt:61/96/103` 的 `expires_in` 示例为 **3600 秒（1 小时）**。原文未解释差异（`expires_in` 也可能只是示例值而非固定期限）。实际接入建议按更保守的 1 小时处理刷新逻辑，并向平台确认最终口径。【未写明】`refresh_token` 在 `openapi.txt` 中未给出有效期数值（仅 60 天口径见于 `third-party-app.txt:70`）。

### 9.2 七个 Scope

【官方明写】权限列表共 **7 个 Scope** `[third-party-app.txt:71-80]`：

| # | 分类 | Scope | 权限名称 | 描述 |
| --- | --- | --- | --- | --- |
| 1 | 用户资料 | `user.profile.readable` | 读取个人资料 | 读取用户的昵称和头像 |
| 2 | 用户资料 | `user.contact.readable` | 验证联系方式 | 校验调用方提供的手机号是否与用户的手机号一致 |
| 3 | 积分与权益 | `user.credit.exchange` | 卡券兑换积分 | 使用卡券或兑换码为用户兑换 WorkBuddy 积分 |
| 4 | 云端任务 | `user.task.invokable` | 创建并执行云端任务 | 允许应用按照用户的指令创建并执行云端任务 |
| 5 | 云端任务 | `user.task.readable` | 读取任务列表与详情 | 允许应用读取用户的云端任务列表及任务详情 |
| 6 | 本地助理 | `user.localassistant.invokable` | 向本地助理发送消息 | 向本地助理（用户 PC 端）发送消息，驱动用户本机 Agent 执行任务 |
| 7 | 本地助理 | `user.localassistant.readable` | 读取本地助理在线状态与消息历史 | 读取本地助理（用户 PC 端）的在线状态与会话消息历史 |

申请规则 `[third-party-app.txt:81-87]`：步骤为「选择 Scope → 说明使用场景和必要性 → 提交审核」；硬件接入应用可按业务需要申请**全部** Scope；积分兑换应用**仅开放部分权限**（如 `user.credit.exchange`），不提供其他能力域选项；遵循最小权限原则，用户授权时仅请求当前操作所需 Scope。

## 10. 分享能力接入

### 10.1 开通条件与客户端版本要求

【官方明写】

> 原文：「WorkBuddy 分享功能已向通过企业认证的开发者开放。」`[third-party-app.txt:91]`

- 注册分享应用按「基础配置 → 应用平台信息」两步填写，提交审核后生成应用 ID，审核通过后生成密钥，即获得分享接入权限 `[third-party-app.txt:91]`；
- 支持 PC 端（Windows / macOS）与移动端（Android / iOS / 鸿蒙）接入 `[third-party-app.txt:92]`；
- 用户使用的 WorkBuddy 客户端须为 **5.8.0 及以上版本**，更低版本无法唤起分享 `[third-party-app.txt:94,203]`；
- 审核周期 **7 个工作日内**；审核期间可「撤回申请」回到编辑态；结果经开放平台通知中心、端内消息中心、开发者邮箱三渠道通知；驳回可修改后重新提交，应用 ID 不变；基础信息提交后固化，如需变更由平台处理，后续可随时「新增端」`[third-party-app.txt:95,153-160]`；
- 申诉邮箱：`openworkbuddy@tencent.com`（应用名称/标识被占用时，附软著、应用市场后台截图等归属材料）`[third-party-app.txt:173-177]`。

### 10.2 基础配置要求（名称 / logo / 官网备案）

【官方明写】`[third-party-app.txt:96-102]`：

| 字段 | 必填 | 填写说明 |
| --- | --- | --- |
| 应用名称 | 是 | **全平台唯一，重名无法提交**；如实填写产品名称，与应用官网介绍一致；**不可使用「Demo」「test」「测试」等字样**，禁止夸大、误导或侵权 |
| 应用 logo | 是 | **不小于 96×96px，不大于 100KB，支持 JPG/PNG**；使用产品真实图标，不得使用未授权的第三方素材 |
| 应用简介 | 是 | 说明服务与功能，用于审核核验真实性，须与应用实际功能一致 |
| 应用官网 | 是 | 须可正常访问（登录页不算）；页面需包含应用介绍、服务功能详情、用户协议、版权信息与**网站备案信息**；备案主体与开放平台认证主体一致时优先通过，不一致时须在申请说明中说明关系 |
| 申请说明 | 否 | 说明需向审核人员交代的情况（如官网需登录查看的账号、主体关系说明） |

### 10.3 各端平台信息与代码签名证书要求

【官方明写】`[third-party-app.txt:103-152]`：先勾选接入端（至少一个），勾中的端各展开一张信息卡。

| 端 | 关键字段（必填） | 开发方式 | 要点 |
| --- | --- | --- | --- |
| Windows | Windows 应用标识（主程序 exe 名或产品名，勿填反域名格式）、代码签名主体（签名证书 Subject）、代码签名证书指纹（Thumbprint，**40 位十六进制**，去掉每两位间空格）、应用已上架（选「是」需提供 Microsoft 商店或官网下载链接） | 固定 deeplink | 应用须使用代码签名证书签名后发布（**OV / EV 证书需企业实名申请**），**自签名或未签名的应用无法通过审核** `[third-party-app.txt:105-116]` |
| macOS | Bundle ID、Team ID（Apple 分配的 **10 位**标识）、应用已上架 | 固定 deeplink | 桌面端唤起时不校验发起方应用签名；主体与指纹/Team ID 用于登记、唯一性校验与审核核验，**填错不会导致唤起失败，但会在审核阶段被驳回** `[third-party-app.txt:117-127]` |
| iOS | Bundle ID、测试版本 Bundle ID（可选）、Universal Links（**https 开头、以 / 结尾**，建议带 path；SDK 调用时校验匹配）、应用已上架（App Store 链接） | 固定 SDK | Debug 与 Release Bundle ID 不同时两个都要登记；开发证书与分发证书环境不一致也会被拒 `[third-party-app.txt:128-132,199]` |
| Android | 应用签名（由 keystore 决定，用于二次身份校验）、应用包名（与正式发布一致）、应用已上架（Google Play 或各市场链接，**不允许直接使用 APK 下载地址，长度 ≤ 256 字节**）、版权证明图（软著证书，**最多 3 张**，jpg/png/jpeg，**单张 ≤ 5MB**）、应用市场截图（含名称、包名、签名等，**最多 3 张**，同上格式与大小） | 固定 SDK | Debug 与 Release 签名不同需分别登记；商店重签名需登记商店后台提供的信息 `[third-party-app.txt:135-142,198]` |
| 鸿蒙 | Bundle ID、identifier（appIdentifier）、应用已上架、应用名称（**≤ 256 字节**，需可搜索下载）、版权证明图（最多 3 张，单张 ≤ 5MB）、应用市场截图（最多 3 张） | 固定 SDK | 调试签名与发布签名的 appIdentifier、证书指纹不同需分别登记 `[third-party-app.txt:143-151,200]` |

【官方明写】字段用途：移动端 Bundle ID / 应用包名、appIdentifier 与应用签名在 SDK 发起分享时由 WorkBuddy 与登记信息比对，不一致时分享被拒绝；Universal Links 用于校验唤起链路是否来自登记的应用 `[third-party-app.txt:152]`。

### 10.4 SDK 密钥（RSA-2048、最多 10 对）

【官方明写】`[third-party-app.txt:161-172]`：

| 项 | 规则 |
| --- | --- |
| 生成入口 | 应用详情点击「随机生成密钥对」；**仅主体超管可操作** |
| 生成方式 | 浏览器本地生成非对称密钥对（**RSA-2048**，私钥为 **PKCS#8 PEM** 格式，签名算法 **RSAwithSHA256、PSS 填充**），私钥不经过平台服务端 |
| 密钥标识 | 生成后展示 `kid`，调用分享能力时随签名参数传入；WorkBuddy 按 `kid` 取对应公钥验签 |
| 生效 | 生成即生效，无需保存；公钥立即参与验签 |
| 私钥保管 | 弹窗展示公钥与私钥，私钥支持一键复制并提示「私钥仅本次展示，关闭后不再显示，请立即复制保存」；平台不保存私钥，丢失需重新生成；私钥请保存在服务端，不要放入网页、桌面应用或移动应用安装包 |
| 数量 | 同时有效的密钥**最多 10 对**；达上限需先删除不用的密钥再生成 |
| 多对并存 | 多对可同时有效，各有独立 `kid`；可平滑轮换（先生成新的、签名切到新 `kid` 后再删除旧的） |
| 删除 | 删除即时生效，该 `kid` 失效，仍用旧 `kid` 签名的调用将验签失败 |
| 公钥 | 密钥列表逐对展示 `kid`、公钥指纹、生成时间与最近使用时间；私钥仅在生成弹窗出现一次 |

【文档内部不一致】填充方式口径冲突：密钥生成章节写「签名算法 RSAwithSHA256、**PSS 填充**」`[third-party-app.txt:165]`；PC 端示例用 `RSA_PKCS1_PADDING` `[third-party-app.txt:248]`，OpenSDK 签名手册写「RS256：**RSA PKCS#1 v1.5 填充**、SHA-256 摘要」`[third-party-app.txt:298]`。PC 端场景与移动端 SDK 场景的签名实现口径不同，接入时须分别按对应章节校验【推断】。

【文档内部不一致】PC 端签名串是否包含 `scene`：代码示例的待签名串含 `scene=${b64(packet.scene)}` `[third-party-app.txt:242]`，且「前六项参与签名，加上 sig 共七项」`[third-party-app.txt:276]` 指向 `scene` 参与签名；但详细步骤文字写「按 appId → kid → message → nonce → timestamp 拼接」`[third-party-app.txt:304-305]` 未含 `scene`。建议以代码示例 + 「前六项参与签名」为准，并向平台确认【推断】。

### 10.5 签名包参数与时间窗口

**PC 端 HTTPS 中间页**（`https://workbuddy.cn/app/open-deeplink`）七个查询参数 `[third-party-app.txt:256-276]`：

| 参数 | 传输类型 | 格式与含义 |
| --- | --- | --- |
| `appId` | string | 开放平台分配的应用标识 |
| `kid` | string | 与本次签名私钥配套的密钥标识 |
| `message` | string | UTF-8 JSON 的标准 Base64；**原始 JSON 最多 16,384 字节（16 KiB）** |
| `nonce` | string | 安全随机 16 字节转 **32 位小写十六进制**（仅 0–9、a–f） |
| `scene` | string | 当前固定为 **`newTask`** |
| `timestamp` | string | **Unix 秒级**时间戳十进制字符串，不是毫秒 |
| `sig` | string | RS256 签名二进制的标准 Base64；**本身不参与签名** |

> 原文：「要求 -30 ≤ 平台当前时间 − timestamp ≤ 300，单位秒。同次分享重试保留原包；发起新分享或包过期后重新生成 nonce、timestamp、sig。同一 appId + nonce 最多允许应用内验签成功 3 次。」`[third-party-app.txt:308]`

**移动端 OpenSDK 签名包五个字段** `[third-party-app.txt:1193-1201]`：`kid`（与登记、register 值完全一致）、`message`（业务清单 JSON 的 UTF-8 字节标准 Base64，解码后 **1–16,384 字节**，编码后最多 **21,848 字符**，须规范编码）、`nonce`（**16–64 字符**，仅 ASCII 字母、数字、`_`、`-`，每次分享重新生成）、`timestamp`（Unix 秒，**1–10 位十进制字符串，无前导零，保持字符串类型**）、`sig`（RSA 签名字节标准 Base64）。`appId` 不在签名包中，由 SDK 自动随包提交。

**时间窗口与次数校验规则** `[third-party-app.txt:1376-1386]`：

| 检查项 | 规则 | 不通过时 |
| --- | --- | --- |
| `kid` | 与 register 的 `kid` 完全一致 | SDK 直接返回 `FAILED / INVALID_SIGNATURE`，不拉起 WorkBuddy |
| 字段完整性 | 5 个字段都是非空字符串，无多余字段 | WorkBuddy 拒绝 |
| 时间窗口 | **-30 ≤ now − timestamp ≤ 300** 秒 | WorkBuddy 拒绝 |
| 验签 | 开放平台用 `kid` 对应公钥验证 `sig` | WorkBuddy 拒绝 |
| 使用次数 | 同一 `appId + nonce` 在开放平台**最多验证成功 3 次** | 超出后 WorkBuddy 拒绝 |
| 本地去重 | 同一设备上，同一 `appId + nonce` 只会被采用一次 | 按重复请求忽略 |
| 终端身份 | 登记信息、请求身份、清单身份三者一致 | WorkBuddy 拒绝 |
| 内容摘要 | 实际收到内容逐项匹配清单 | WorkBuddy 拒绝 |

> 原文：「WorkBuddy 每次收到请求只验签一次，不会自动重试；验签失败也不会改用无签名模式。」`[third-party-app.txt:1386]`

业务清单格式 `workbuddy.share.v1`，含 `format`、`clientPlatform`（`android` / `ios` / `harmonyos`）、`type`（`TEXT` / `LINK` / `IMAGE` / `FILE`）、`callerIdentity`、`payload`、`metadata`、可选 `suggestions`；文本类字段摘要对象为 `{"byteCount": <原始 UTF-8 字节数>, "sha256": "<64 位小写十六进制>"}` `[third-party-app.txt:1206-1252]`。

### 10.6 大小与格式限制（汇总）

【官方明写】`[third-party-app.txt:1137-1155,1404-1406]`；等于上限允许，超过返回 `FAILED / PAYLOAD_TOO_LARGE`：

| 字段 / 资源 | 上限 | 计算方式 |
| --- | --- | --- |
| 文本 | **64 KiB** | UTF-8 字节数 |
| 链接 | **16 KiB** | UTF-8 字节数 |
| 标题 / 描述 | **1 KiB / 4 KiB** | UTF-8 字节数 |
| 缩略图 | **256 KiB** | 原始字节数 |
| 图片 | **20 MiB** | 原始字节数 |
| 文件 | **100 MiB** | 原始字节数 |
| 文件名 / MIME 提示 | **255 / 127 字节** | UTF-8 字节数 |
| 图片和缩略图尺寸 | 每边 ≤ **16,384** 像素，总像素 ≤ **40,000,000** | 原始编码尺寸，不考虑 EXIF 旋转 |
| 推荐建议 | 最多保留 **3 条**，每条最多显示前 **14 个字符** | 整体封装预算：JSON **1 MiB**、URL **1.5 MiB** |
| PC 端消息原始 JSON | **16,384 字节（16 KiB）** | `message` 字段 Base64 编码前 |
| PC 端 `promptContentBlocks` | 最多 **50 个**；文本类内容合计不超过 **8,000 字符** | `[third-party-app.txt:296]` |
| PC 端分享标题 / 描述 | 不超过 **50 字 / 200 字** | `[third-party-app.txt:279-280]` |

格式要求：文本不能为空/纯空白；链接须带主机名的绝对 http/https URL（不能含空白、控制字符、反斜杠或用户名密码，百分号转义合法，端口 0–65535，主机名 ASCII，国际化域名先转 Punycode）；文件名不能为空/`.`/`..`、不含路径分隔符或控制字符；MIME 为 `type/subtype` 不带参数；图片/缩略图仅 PNG/JPEG（不支持返回 `UNSUPPORTED_MEDIA_TYPE`）；空媒体返回 `INVALID_REQUEST` `[third-party-app.txt:1149-1155]`。

【文档内部不一致】Android 环境要求在两处冲突：「接入指南」写最低 **Android 5.0（API 21）**、JDK 17、**compileSdk 34** `[third-party-app.txt:577-578]`；「SDK 版本说明」写 **Android 6.0（API 23）** 及以上、JDK 17、**compileSdk 35** `[third-party-app.txt:1404]`。实际以发行包为准，需向平台确认。

### 10.7 各端 SDK 要点（客户端版本要求）

| 端 | 系统/构建要求 | SDK 包 | 登记身份 | 特殊配置 |
| --- | --- | --- | --- | --- |
| PC（Windows/macOS） | WorkBuddy **5.8.0 及以上** | HTTPS 中间页 deeplink | Windows 代码签名主体/指纹、macOS Bundle ID/Team ID（不校验发起方签名） | `scene=newTask`；输入框已有内容则覆盖，否则创建新任务并填充 `[third-party-app.txt:203-207]` |
| iOS | **iOS 15.0+**；真机 arm64，模拟器 arm64/x86_64；发行包用 **Xcode 26.3 / Swift 6.2.4** 构建验证；SPM 或 CocoaPods（同一 target 只能选一种） | `WorkBuddyOpenSDK-0.1.0.zip` | Bundle ID（Debug/Release 不同都要登记）；**SDK 不采集也不需要 Team ID** | `Info.plist` 的 `LSApplicationQueriesSchemes` 追加 `workbuddy`、`workbuddy-opensdk`，且须在前 **50** 项内；不需要 URL Types / Universal Links / 回调 `[third-party-app.txt:326-383,338]` |
| Android | **Android 5.0（API 21）/ 6.0（API 23）**（口径冲突见上）；JDK 17；compileSdk 34/35；启用 AndroidX；Kotlin 协程 | `WorkBuddyOpenSDK-Android-0.1.0.zip`（本地 Maven，`com.tencent.workbuddy:open-sdk:0.1.0`） | 包名 + 签名证书 **SHA-256 指纹（64 位大写十六进制、无冒号）** | AAR 自动合并 `<queries>` 与 FileProvider；无需 `QUERY_ALL_PACKAGES`；WorkBuddy 包名 `com.tencent.workbuddy.app`、versionName ≥ **1.0.0**、声明 OpenSDK 协议 v1 `[third-party-app.txt:575-628]` |
| 鸿蒙 | **HarmonyOS 6.0.0（API 20）及以上**；DevEco Studio / OHPM；Stage 模型 | `workbuddy-open-sdk-0.1.0.har`（`@workbuddy/open-sdk`） | bundleName、appIdentifier、证书 SHA-256 指纹（64 位大写无冒号） | `module.json5` 的 `querySchemes` 追加 `workbuddy`、`workbuddy-opensdk`（最多 **50** 项）；分享图片/文件/缩略图时 register 必须传 `cacheDir` `[third-party-app.txt:818-909]` |

SDK 版本均为 **0.1.0**（首发版本），服务提供方：腾讯云计算（北京）有限责任公司 `[third-party-app.txt:1401-1426]`。

其他资源时限：Android/鸿蒙媒体副本最多 **4 个请求**、每个最长 **10 分钟** `[third-party-app.txt:812,1093,1167]`；iOS 原始大小 ≥ **460,800 字节（450 KiB）** 的图片/文件走本地剪贴板，**10 分钟**过期，不跨设备同步 `[third-party-app.txt:568,1168]`；WorkBuddy 侧未登录请求有效期约 **5 分钟** `[third-party-app.txt:1469]`；WorkBuddy 插入附件单文件业务限制 **20 MiB**（SDK 允许 100 MiB）`[third-party-app.txt:1121,1477]`。

### 10.8 错误码与结果

【官方明写】`ShareResult` 三端字段一致：`requestId`（SDK 生成的 UUID，仅用于关联日志，非服务端 ID）、`status`、`errorCode`（仅 `FAILED` 时有值）`[third-party-app.txt:1427-1434]`。

| `ShareStatus` | 含义 |
| --- | --- |
| `HANDED_OFF` | 系统已接受拉起 WorkBuddy，内容已交出；**不代表验签通过、内容已进入输入框或用户已发送** |
| `FAILED` | 本次没有交出内容，原因见 `errorCode` |
| `CANCELLED` | 预留状态，当前内置 transport 不会返回；Android 抛 `CancellationException`，iOS 抛 `CancellationError`，鸿蒙无取消入口 |

`ShareErrorCode` `[third-party-app.txt:1440-1451]`：`NOT_REGISTERED`、`NOT_IMPLEMENTED`、`INVALID_REQUEST`、`INVALID_SIGNATURE`（kid 不符或字段格式问题，**不是验签结果**）、`PAYLOAD_TOO_LARGE`、`UNSUPPORTED_MEDIA_TYPE`、`RESOURCE_UNAVAILABLE`、`UNAVAILABLE`、`UNSUPPORTED_CAPABILITY`、`TRANSPORT_FAILURE`。

`AppInstallationStatus`：`DETECTED`（检出稳定入口，不代表支持分享）、`NOT_DETECTED`（不能据此断定未安装）、`UNKNOWN`（未声明白名单或查询失败）`[third-party-app.txt:1462-1466]`。

### 10.9 隐私合规与未成年人条款

【官方明写】`[third-party-app.txt:1482-1588,1589-1666]`：

**合规使用指南要点**：
- 接入/升级至满足监管新规的最新 SDK 版本，避免 APP 被通报或下架；平台通过官网公告、站内信、邮件等提醒更新 `[third-party-app.txt:1484-1486]`；
- APP 隐私政策须披露第三方 SDK 名称、提供方、目的、信息类型、隐私政策链接，并在登录注册页及首次运行时以弹窗/链接等醒目方式告知，取得用户自愿明确同意 `[third-party-app.txt:1487-1488]`；
- **获得用户同意后再初始化 SDK**（`register` 仅初始化、不获取个人信息）；不得在同意前动态申请敏感权限或私自采集（尤其 Android_ID、OAID、IMEI、MAC 地址、硬件序列号、应用安装列表）；不得在后台/未激活状态请求 SDK 服务 `[third-party-app.txt:1517-1523]`；
- 可选个人信息：分享元数据（标题、描述、缩略图）与签名信息；不传 `metadata` 不处理标题/描述/缩略图，不传 `signature` 不处理签名，不调用 `checkAppInstallation` 不查询安装状态 `[third-party-app.txt:1529-1530,1617]`；
- 唯一需申请的系统权限：**iOS 剪切板权限**（用户主动触发分享、拉起 WorkBuddy 时），Android/鸿蒙不申请权限 `[third-party-app.txt:1526-1528,1618]`；
- SDK 不具备自启动/关联启动能力；启动其他应用（分享拉起 WorkBuddy、打开应用商店）须在隐私政策告知、征得同意并提供关闭方式 `[third-party-app.txt:1544-1549]`；
- 平台可能进行个人信息保护合规审查（要求提供合法来源证明、查阅隐私政策、试用 APP），不合规可要求整改或拒绝使用 `[third-party-app.txt:1571-1576]`。

**个人信息保护规则要点**：更新/生效日期 **2026-10-31** `[third-party-app.txt:1590-1591]`；收集应用身份信息（包名/Bundle ID/Bundle Name/appIdentifier/签名证书 SHA-256 指纹）、分享内容（文本、链接 URL、图片、文件及文件名、MIME 类型、字节数、SHA-256）、分享元数据、签名信息（`kid`/`message`/`nonce`/`timestamp`/`sig`）、`requestId`、安装状态与分享能力标识（Android 读版本号），均为设备本地处理、应用间安全交接、**不上传服务器** `[third-party-app.txt:1605-1616]`；**不处理敏感个人信息** `[third-party-app.txt:1616]`；不与关联公司/合作伙伴/第三方共享，不公开披露（法定情形与单独同意除外）；个人信息存储在**中华人民共和国境内**；仅在实现目的所必需的最短时间内保留（法定例外除外）`[third-party-app.txt:1627-1647]`；联系渠道 `https://kf.qq.com/`、`Dataprivacy@tencent.com`、邮寄深圳市南山区海天二路 33 号腾讯滨海大厦数据隐私保护部（邮编 518054），**15 个工作日**或法定期限内反馈 `[third-party-app.txt:1556-1561,1661-1666]`。

> 原文：「本 SDK 产品主要面向成年人。若您是开发者，如果终端用户是未满 14 周岁的未成年人（"儿童"），您应当向儿童的父母或其他监护人告知本规则，并在征得儿童的父母或其他监护人同意的前提下处理儿童个人信息。如果我们发现开发者未征得儿童监护人同意向我们提供儿童个人信息的，我们将会采取措施尽快删除。」`[third-party-app.txt:1654-1656]`

---

# 第三部分 Open API 接口

## 11. 七类接口概览

【官方明写】`[openapi.txt:4-12]`：

| # | 类别 | 能力 |
| --- | --- | --- |
| 1 | 认证授权 API | 完成用户授权并换取访问凭证 |
| 2 | 个人资料 API | 获取用户昵称和头像、校验调用方提供的手机号 |
| 3 | 本地助理 API | 查询 PC 端本地助理状态、发送消息和查询消息历史 |
| 4 | 云端任务 API | 创建、查询云端任务，并获取任务对应的 ACP 连接信息 |
| 5 | ACP 通道 | 建立云端任务的实时双向通信通道，并进行协议消息交互 |
| 6 | 会话产物 | 查询云端会话产生的计划、任务、媒体和总结等产物 |
| 7 | 兑换码核销 API | 通过兑换码或卡券为当前授权用户发放积分 |

准备工作：需注册开发者账号，并拥有已创建的第三方应用（如硬件应用或 Buddy 应用），获得 `clientId` 和 `clientSecret` `[openapi.txt:13-14]`。

## 12. 认证授权 API

【官方明写】基于 OAuth 2.1 授权码流程 `[openapi.txt:17]`。

**请求用户授权**：`GET https://www.workbuddy.cn/openapi/v2/authorize`（`Accept: text/html`）`[openapi.txt:21-32]`。

| 参数 | 类型 | 必填 | 示例值 | 描述 |
| --- | --- | --- | --- | --- |
| `response_type` | String | 是 | `code` | 固定值 `code` |
| `client_id` | String | 是 | `app_7a3f2b...` | 应用注册后获得的应用 ID |
| `redirect_uri` | String | 是 | `https://example.com/callback` | 须在「硬件接入」或「Buddy 应用」配置的「OAuth 回调地址」集合内 |
| `scope` | String | 否 | `user.task.readable user.task.invokable` | 多个以空格分隔，须在「授权列表」集合内；不传则为应用完整「授权列表」 |
| `state` | String | 建议 | `a1b2c3_random_xyz` | 随机字符串，防 CSRF，回调时原样返回 |
| `prompt` | String | 否 | `consent`（当前仅支持 consent） | 已有有效授权记录时仍要求用户授权 |

**重定向回调**：`code`（授权码，**一次性使用，有效期 10 分钟**）、`state`（与请求一致，应用应校验）`[openapi.txt:33-38]`。

**换取 Token**：`POST https://www.workbuddy.cn/openapi/v2/token`，`Content-Type: application/x-www-form-urlencoded`，权限要求「无（使用 client_secret 进行应用身份验证）」`[openapi.txt:39-64]`。请求体：`grant_type=authorization_code`、`code`、`client_id`、`client_secret`（**严禁在前端或客户端代码中暴露**）、`redirect_uri`（**必须与 /authorize 阶段字节级完全一致**）。响应体：`access_token`、`token_type: Bearer`、`expires_in: 3600`（单位秒）、`refresh_token`（仅 authorization_code 模式返回）、`scope`、`open_id`。

**刷新 Token**：同端点，`grant_type=refresh_token` + `refresh_token` + `client_id` + `client_secret`，响应结构同上 `[openapi.txt:73-107]`。

> 【文档内部不一致】access_token 有效期：本节 `expires_in: 3600`（1 小时）与 `third-party-app.txt:69` 的「24 小时」冲突，详见第 9.1 节。

## 13. 个人资料 API

【官方明写】`[openapi.txt:108-162]`：

| 接口 | 方法 / URL | 权限 | 要点 |
| --- | --- | --- | --- |
| 获取用户资料 | `GET /openapi/v2/user/profile` | `user.profile.readable` | 返回 `nickname`（昵称）、`avatar`（头像） |
| 验证用户联系方式 | `POST /openapi/v2/user/phoneverification` | `user.contact.readable` | 校验调用方手机号是否与当前授权用户绑定手机号一致；**只返回匹配结果 `matched`，不返回真实或脱敏手机号** |

手机号格式要求 `[openapi.txt:149-153]`：中国大陆支持 `13812345678` 或 `+8613812345678`；支持空格、短横线和括号等常见分隔形式；香港、澳门手机号**必须明确携带 `+852` 或 `+853`**；不接受未携带国家码的 8 位号码。

## 14. 本地助理 API

【官方明写】`[openapi.txt:163-263]`：

| 接口 | 方法 / URL | 权限 | 要点 |
| --- | --- | --- | --- |
| 查询在线状态 | `GET /openapi/v2/localassistant` | `user.localassistant.readable` | 返回 `online`（bool） |
| 发送消息 | `POST /openapi/v2/localassistant/message` | `user.localassistant.invokable` | `msg_type` 允许 `text`、`permission_response`；返回 `message_id` |
| 查询消息历史 | `GET /openapi/v2/localassistant/message` | `user.localassistant.readable` | 分页模式 `limit`（默认 20，**上限 100**）、`offset`（默认 0）；增量模式传 `message_id`，仅返回该消息之后产生的消息（用于轮询助理回复） |

`permission_response` 的 `content` **仍是字符串**，内部承载序列化 JSON：`outcome`（回答问卷时为 `selected`）、`requestId`（须与下行 permission 请求一致）、`answers`（key 为 `q_0`、`q_1`…；单选值为字符串，多选值为字符串数组）`[openapi.txt:200-216]`。

消息元素字段：`message_id`、`role`（`user` / `assistant`）、`content`（恒为数组，无值给 `[]`，不省 key）、`msg_type`、`created_at`（ISO8601）、`attachments`（恒为数组）、`metadata`（恒为对象）`[openapi.txt:252-263]`。

## 15. 云端任务 API

【官方明写】`[openapi.txt:264-426]`：

| 接口 | 方法 / URL | 权限 | 要点 |
| --- | --- | --- | --- |
| 创建任务 | `POST /openapi/v2/tasks` | `user.task.invokable` | 必填 `prompt`（初始指令），可选 `name`（不传由服务端按 prompt 生成）；返回 `201 Created` |
| 查询任务列表 | `GET /openapi/v2/tasks` | `user.task.readable` | `page` 默认 1（非整数/小于 1 按 1），`size` 默认 20（非整数/小于 1 按 20，**最大 100，超过按 100**）；**不返回 `token` 与 `expire_at`** |
| 查询单个任务 | `GET /openapi/v2/tasks/{task_id}` | `user.task.readable` | 可获取新的 ACP link/token；创建后若暂时没有 link/token 可轮询补齐 |

创建/查询响应字段：`task_id`（对应 agentserver conversation ID，必返）、`status`（必返）、`name`、`link`（ACP 连接地址）、`token`（ACP 网关鉴权凭据）、`expire_at`（Unix 秒级时间戳）、`sandboxLink`、`sandboxDataLink` `[openapi.txt:299-308,406-415]`。

`status` 枚举（9 个）`[openapi.txt:309-319,416-426]`：`CREATING`（创建任务和沙箱）、`idle`（空闲等待执行）、`planning`（规划中）、`working`（执行中）、`pending`（暂停/等待外部输入）、`completed`、`failed`、`archived`、`deleted`。

## 16. ACP 通道

【官方明写】`[openapi.txt:427-508]`：ACP（Agent Client Protocol）基于 **SSE 长连接 + JSON-RPC 2.0**，采用**双通道模型**：

| 通道 | 请求 | 请求头 | 说明 |
| --- | --- | --- | --- |
| 接收通道 | `GET {link}` | `Authorization: Bearer {token}`、`Accept: text/event-stream` | 建立 SSE 长连接接收服务端推送；响应头 `Acp-Connection-Id` 为本次连接标识 |
| 发送通道 | `POST {link}` | 同上 + `Content-Type: application/json`，并回传 `Acp-Connection-Id` | Body 为 JSON-RPC 请求；返回结果与流式回答通过 SSE 异步推回 |

token 说明 `[openapi.txt:433]`：

> 原文：「token：仅用于 ACP 通道鉴权，因 Agent 底层沙箱环境差异 token 有效期存在不同，通常为 3 天、不过也有可能很短，调用方如果遇到 ACP 的请求出现 401，可以使用 GET /tasks/{task_id} 获取新的 token。」`[openapi.txt:433]`

对话流程（建连后依次调用）`[openapi.txt:434-471]`：`initialize`（协商协议版本与客户端能力，`protocolVersion: 1`，先调用一次）→ `session/load`（`params.sessionId` 传 `task_id`，`cwd: "/workspace"`）→ `session/prompt`（`prompt` 为 `ContentBlock` 数组，元素含 `type=text` 与 `text`；追问复用同一 `sessionId`）。

服务端消息 `[openapi.txt:472-480]`：Notification（无 id，如 `session/update` 流式增量）、Server-to-Client Request（有 id，如 `session/request_permission` 工具授权/AskUserQuestion，需通过 `Acp-Connection-Id` 回 response）、对 `session/prompt` 的 Response（**本轮结束的权威信号**，含 `stopReason` + `usage`）。`stopReason` 取值：`end_turn` / `max_tokens` / `max_turn_requests` / `refusal` / `cancelled`。

扩展方法 `_codebuddy.ai/artifact` `[openapi.txt:481-508]`：以 `_codebuddy.ai/` 为前缀的私有扩展 notification（无 id、无需应答，客户端未识别可安全忽略）；`event` 三值 `created`（完整对象）/ `updated`（完整对象整体覆盖，非 diff）/ `deleted`（仅保证 `type` 与 `uri`）；客户端以 `artifact.uri` 为主键做 upsert/delete，重复 `created` 视为 `updated`。

## 17. 会话产物（Artifact）

【官方明写】`[openapi.txt:509-624]`：

| 项 | 内容 |
| --- | --- |
| 全量拉取 | `GET {sandbox_url}/api/session/artifacts`，Header `Authorization: Bearer {task_ticket}`；`sandbox_url` 由任务返回 `link` 去掉末尾 `/acp` 得到 |
| 鉴权 | `task_ticket` 与 ACP 通道共用同一份；过期返回 HTTP **401**，调用「查询云端任务」换新后重试 |
| 过滤参数 | `sessionId`（多 session 必填）、`type`（`plan` / `tasks` / `media` / `overview`，省略返回全部）、`startMs` / `endMs`（epoch 毫秒边界）、`limit`（**[1, 500]**，省略或 0 不分页）、`offset`（≥0，默认 0） |
| 响应 | `code`（0 成功）、`msg`、`data.sessionId`、`data.artifacts[]`、`data.pagination`、`data.filter`；Entry 含 `sessionId`、`event`、`artifact`、`md5`（可选）、`url`（仅 media） |

Artifact 公共字段：`type`、`uri`（主键，云端 `agent:///artifacts/...`、本地 `file:///...`）、`name`、`title`、`description`、`mimeType`、`createdAt`、`updatedAt`（时间均为 epoch 毫秒）`[openapi.txt:578-587]`。分类型字段：`plan`（`text`、`version` 递增、`previousText`、`enableEdit`）、`tasks`（`tasks[]` 含 `id`/`content`/`status`（`pending`/`in_progress`/`completed`/`cancelled`）/`order`、`enableEdit`）、`media`（`mimeType`、`size`、`contentType`、`width`、`height`）、`overview`（`text`）`[openapi.txt:588-609]`。媒体下载优先用 Entry 的 `url`，未提供时将 `agent:///` 替换为 `{sandbox_url}/` 并复用同一 `task_ticket` `[openapi.txt:606]`。

错误响应：200/`code 0` 成功；400/`code 1` 参数非法（如 `sessionId is required`、`invalid type`）；401 `task_ticket` 缺失/无效/过期；404/`code 1` 会话不存在 `[openapi.txt:610-620]`。使用建议：首屏 REST 拉全量按 `uri` 建索引，SSE 增量 upsert/delete，二者组合天然幂等 `[openapi.txt:621-624]`。

## 18. 兑换码核销 API

【官方明写】`[openapi.txt:625-666]`：`POST https://www.workbuddy.cn/openapi/v2/redemptions`，权限 `user.credit.exchange`，`Content-Type: application/json`。

> 原文：「通过核销兑换码或卡券，为当前授权用户发放积分（credits）。接口支持单码模式和双码模式。」`[openapi.txt:627]`

| 字段 | 类型 | 必填 | 含义 |
| --- | --- | --- | --- |
| `code` | string | 单码模式必填 | 运营平台兑换码，如 `CODE-OPER-8888`；**1–64 字符** |
| `gift_key` | string | 双码模式必填 | 云平台卡号（卡 key），如 `GK-000001`；**6–64 字符** |
| `gift_code` | string | 双码模式必填 | 云平台卡密；**8–64 字符** |
| `request_id` | string | 是 | 幂等/防重请求号，长度 **8–64**（示例为 UUID） |

响应（200）：`status`（如 `success`）、`flow_no`（核销流水号）、`credits`（本次发放积分，int64）、`open_id`（领取用户 open_id，pairwise，按应用维度隔离）`[openapi.txt:656-666]`。`invalid_grant` 场景下核销码已用/过期/耗尽视为**终态勿重试** `[openapi.txt:678]`。

## 19. 错误码与 429 退避

【官方明写】统一返回码规范 `[openapi.txt:670-697]`（按 HTTP 状态码分组）：

| HTTP | 业务码 | 描述 | 排查建议 |
| --- | --- | --- | --- |
| 200 / 201 | `success` | 请求成功 | — |
| 400 | `invalid_request` | 参数错误（缺参/格式非法/body 解析失败/参数越权组合） | 确认参数合法、必填补齐 |
| 400 | `unsupported_grant_type` | 不支持的 grant_type | 使用受支持的 grant_type |
| 400 | `unsupported_response_type` | response_type 非 code | 固定 `response_type=code` |
| 400 | `invalid_grant` | 授权码/refresh_token 失效或不匹配；核销码已用/过期/耗尽 | 重新走授权流换新码；核销类视为终态勿重试 |
| 400 | `invalid_scope` | 应用无绑定 scope 或请求越权 | 绑定 scope，请求收敛到绑定集内 |
| 400 | `authorization_pending` | 设备授权轮询中，用户尚未操作 | 按 interval 正常轮询 |
| 400 | `slow_down` | 设备授权轮询过快 | 轮询间隔**增加 5 秒**后再试 |
| 400 | `expired_token` | device_code 过期/已消费 | 重新发起 device_auth |
| 401 | `invalid_token` | 鉴权未通过（缺 Bearer/验签失败/缺 subject·client） | 确认鉴权三元组合法有效、token 未过期 |
| 401 | `invalid_client` | 应用凭据无效或状态非 active | 核对 client_id/client_secret 及应用状态 |
| 401 | `unauthorized_client` | 应用状态非 active（device_auth） | 确认应用已启用 |
| 401 | `Unauthorized` | paysign 缺登录态（uid 为空） | 确认已登录并带有效登录态 |
| 403 | `access_denied` | 不允许访问资源（未授权/应用非 active/下游 403） | 确认权限、用户已授权 |
| 403 | `insufficient_scope` | token scope 不满足端点要求 | 按 `WWW-Authenticate` 提示补足 scope |
| 403 | `forbidden` | LocalAssistant 身份缺失或下游 401/403 | 检查 token；仍 403 带 request_id 反馈 |
| 403 | `PermissionDenied` | paysign 的 X-Service-Id 不在白名单 | 使用已登记 X-Service-Id 或联系平台加白 |
| 404 | `not_found` / `not found` | 资源不存在（应用/会话/批次/兑换码/消息） | 确认资源标识正确、未被删除 |
| 409 | `invalid_request` | 资源状态冲突（device user_code 已处理） | 该请求已处理，勿重复提交 |
| 412 | `invalid_request` | 前置条件不满足（scene=client 但用户无 active 授权） | 先完成授权再取 code |
| **429** | **`rate_limited`** | **请求数超过限制；收到 429 时按指数退避重试（1s → 2s → 4s）** | 降低调用频率、退避重试 |
| 500 | `server_error` / `server error` / `InternalServerError` | 服务内部错误 | 携带 request_id 联系开发者 |
| 502 | `server error` | LocalAssistant 下游异常（非 401/403/404） | 重试并反馈 request_id |
| 503 | `server_error` / `temporarily unavailable` / `InternalServerError` | 服务不可用（依赖客户端未配置/业务暂不可用） | 联系开发者 |

> 原文：「429 | rate_limited | 请求数超过限制，收到 429 时按指数退避重试（1s → 2s → 4s）」`[openapi.txt:694]`

---

# 第四部分 文档内部不一致与未写明事项（核查标注）

| # | 项 | 标注 | 说明 |
| --- | --- | --- | --- |
| 1 | `access_token` 有效期 | 【文档内部不一致】 | `third-party-app.txt:69` 为 **24 小时**；`openapi.txt:61/96/103` 为 `expires_in: 3600`（1 小时）。原文未解释；按更保守值实现刷新逻辑并确认。 |
| 2 | `refresh_token` 有效期 | 【官方明写 + 局部未写明】 | `third-party-app.txt:70` 为 **60 天**；`openapi.txt` 响应示例未给固定有效期。 |
| 3 | Buddy 应用工作模式数量 | 【文档内部不一致】 | 模块 2 建议 **3–5 个** `[buddy-app.txt:70]`；最佳实践建议 **2–4 个** `[buddy-app.txt:107]`。 |
| 4 | Android SDK 环境 | 【文档内部不一致】 | 接入指南 **Android 5.0/API 21 + compileSdk 34** `[third-party-app.txt:577-578]`；SDK 版本说明 **Android 6.0/API 23 + compileSdk 35** `[third-party-app.txt:1404]`。 |
| 5 | 密钥填充方式 | 【文档内部不一致】 | 密钥生成写 **PSS 填充** `[third-party-app.txt:165]`；PC 端示例 `RSA_PKCS1_PADDING` `[third-party-app.txt:248]`；OpenSDK 手册写 **PKCS#1 v1.5（RS256）** `[third-party-app.txt:298]`。 |
| 6 | PC 端签名串是否含 `scene` | 【文档内部不一致】 | 代码示例与「前六项参与签名」含 `scene` `[third-party-app.txt:242,276]`；步骤文字列五项不含 `scene` `[third-party-app.txt:304-305]`。 |
| 7 | `newTask` 与「不新建会话」 | 【平台差异，非严格冲突】 | PC 端 `scene=newTask`：输入框已有内容则覆盖，否则创建新任务 `[third-party-app.txt:206]`；移动端说明「不会新建会话，也不会自动发送」`[third-party-app.txt:1113]`。 |
| 8 | 团队 ID 口径 | 【场景差异，非冲突】 | macOS 应用登记需 Team ID `[third-party-app.txt:120]`；iOS SDK 注册不采集也不需要 Team ID `[third-party-app.txt:338]`。 |
| 9 | 会话产物 `task_ticket` 与 ACP `token` | 【推断】 | 原文称二者「共用同一份」`[openapi.txt:517]`，ACP 章节称 token 用于 ACP 鉴权 `[openapi.txt:433]`，理解为同一凭据两种称呼；过期换新均走 `GET /tasks/{task_id}`。 |
| 10 | 计费/结算 | 【未写明】 | 三类文档均未出现任何开发者收费条款，详见下节。 |

---

# 第五部分 收费条款结论

**Buddy 应用、第三方应用（含分享 SDK）、Open API 这三类文档均无开发者收费条款**。【官方明写】三份原文（buddy-app.txt、third-party-app.txt、openapi.txt）均未出现收费、定价、分成、抽成、结算、保证金等面向开发者的费用条款；Buddy 应用的创建/审核/发布、企业单授权，第三方应用的应用注册/Scope 申请/分享接入/密钥生成，以及 Open API 的授权与调用流程中均无费用描述。

【官方明写】关于积分的方向必须准确表述：**积分兑换是「通过兑换码或卡券为当前授权用户发放积分（credits）」**，即给用户发积分，而非向开发者收费或分成：

> 原文：「通过核销兑换码或卡券，为当前授权用户发放积分（credits）。」`[openapi.txt:627]`
> 原文：「积分兑换应用面向开发者和合作伙伴开放积分权益兑换能力。应用取得用户授权后，可通过 Open API 使用卡券或兑换码为用户兑换 WorkBuddy 积分（credits），适用于积分发放等场景。」`[third-party-app.txt:49]`

【未写明】积分单价、兑换比例、结算规则、额度上限均未写明；不得从文档推导任何收费或收益分配结论。
