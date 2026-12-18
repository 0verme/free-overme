# OpenRouter 免费模型 免费额度

- 状态：✅ 已实测到账
- 类型：大模型 API
- 额度：免费模型 50 次/天（20 次/分钟，失败也计数、UTC 日重置；累计充值 $10 升 1,000/天，免绑卡可用）
- 核实日期：2026-12-17
- 官方入口：https://openrouter.ai/collections/free-models
- 详情页：https://free.overme.cn/deals/openrouter/
- 免绑卡：是（已确认）
- 数据训练/数据风险：敏感内容不要发
- 周期：每日刷新

## 你需要配合的一步

本人点 OAuth 登录（Google/GitHub）或填邮箱验证码

## 领取规则与停止条件

这不是赠金到账，是 $0 定价的 :free 模型按请求数限额。先查 Settings → Privacy 里免费端点的数据训练开关并汇报；只用 openrouter/free 或 :free 模型，fallback 里绝不混付费模型（混了会真扣费）；不为升限额充值、不绑卡；创建 API Key 后不要展示或外传明文；敏感内容不要发免费端点。

## 实测记录与坑

实测（2026-12-17）：免费模型单选测试回复成功，费用 $0，未混付费模型；新建 API Key 成功。坑：Settings → Privacy 里 Allow free endpoints that train 默认开启，免费端点可能用请求数据训练，敏感内容不要发；关掉后某些模型可能无可用端点。失败请求也计入 50 次/天日限额，免费名单与限额随时会变。

## 代领提示词（复制给你的 Agent）

```
帮我领 OpenRouter 的免费模型额度，官方入口：https://openrouter.ai/collections/free-models 。
要求：用我自己设备的浏览器操作；费用上限 0，不充值、不绑卡、不订阅。注册时遇到 OAuth 授权、邮箱验证码、设密码就停下来等我本人处理。登录后先查 Settings → Privacy 的免费端点数据训练开关并汇报给我；创建 API Key 但不要展示或外传明文；只用 openrouter/free 或 :free 模型发一条测试请求验证 $0，fallback 里绝不混付费模型；不要发送敏感内容。领完汇报日限额（50 次/天、20 次/分钟，失败也计数）和测试结果。
```
