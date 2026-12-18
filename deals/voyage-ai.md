# Voyage AI 免费额度

- 状态：✅ 已实测到账
- 类型：Embedding / Rerank API
- 额度：每模型首 2 亿 Tokens 免费（voyage-4 系列、rerank-3 等当前模型每模型各 2 亿；finance/law 各 5,000 万，Batch API 不适用）
- 核实日期：2026-12-18
- 官方入口：https://docs.voyageai.com/docs/pricing
- 详情页：https://free.overme.cn/deals/voyage-ai/
- 免绑卡：是（已确认）
- 周期：一次性额度

## 你需要配合的一步

本人点 Google OAuth 授权，并完成首次资料与建组织

## 领取规则与停止条件

只用有免费额度的当前模型（voyage-4 系列、rerank-3 / rerank-3-lite 等），旧模型没有免费 tokens。不要用 Batch API——官方写明免费额度不适用于 Batch，Batch 用量会真收费。免费额度用完后按量计费，用量接近上限就停，不要为继续用而绑卡。

## 实测记录与坑

实测到账（2026-12-18）：Google 注册建组织全程未要求绑卡，Billing 页 Free trial 状态、无付款方式；控制台 Usage 的 Free Token 页显示现行 embedding/rerank 模型每模型 200M（2 亿）tokens 免费余额，voyage-law-2 / voyage-finance-2 各 50M，多模态模型另有像素额度，旧版 voyage-3 系列为 0。坑：Batch API 无免费额度、会真收费；免费额度一次性、用完为止，未见月度重置与到期日；API Key 需在控制台手动创建。

## 代领提示词（复制给你的 Agent）

```
帮我领 Voyage AI 的免费额度（每模型首 2 亿 Tokens 免费），官方入口：https://docs.voyageai.com/docs/pricing 。
要求：用我自己设备的浏览器操作；费用上限 0，只开免费档，不绑卡、不订阅、不购买；注册邮箱用我的常用邮箱。只用有免费额度的当前模型（voyage-4 系列、rerank-3 / rerank-3-lite 等），旧模型没有免费 tokens。不要用 Batch API——官方写明免费额度不适用于 Batch，Batch 用量会真收费。免费额度用完后按量计费，用量接近上限就停，不要为继续用而绑卡。遇到设密码、邮箱验证码、扫码、OAuth 授权、绑卡、实名就停下来等我本人处理，不要替我决定。不要勾营销邮件，不要开启数据训练类可选授权，不要多开账号。领完核实额度是否到账（金额、有效期、限制），截图或把页面原文告诉我；不要创建或展示 API Key 明文。
```
