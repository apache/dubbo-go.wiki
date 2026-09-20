# Why delete the Apollo config center?

[讨论目录](https://github.com/apache/dubbo-go/wiki/Discussions) · [GitHub 原讨论](https://github.com/apache/dubbo-go/discussions/2857)

- 编号：#2857
- 分类：General
- 状态：已关闭 / 无已采纳答案
- 创建：2025-05-01T14:03:24Z
- 更新：2026-02-13T02:17:41Z
- 作者：xuzhijvn

> 社区原始记录；其中的建议、未决提案和版本描述需结合 [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration) 核对。快照日期：2026-09-20。

## 讨论正文

I don't understand why the Apollo config center is deleted? As an RPC framework, isn't it a good thing to support more config centers? Just asking, what level of questionnaire is [1928](https://github.com/apache/dubbo-go/issues/1928)

If Apollo Config Center is no longer supported, what are the recommendations for its users? Would the only option be for users to implement Apollo themselves and maintain a private package?


## 评论与回复

### 评论 1 · AlexStocks

[永久链接](https://github.com/apache/dubbo-go/discussions/2857#discussioncomment-13009772) · 2025-05-02T03:22:18Z

Hi @xuzhijvn , thank you for your attention to dubbogo. As a service-govern framework, dubbogo supports so many third-party middleware before which leads to a large maintenance  burden for our community. If you really need it in your com, we can have a talk continuously in this issue.

#### 回复 1.1 · xuzhijvn

[永久链接](https://github.com/apache/dubbo-go/discussions/2857#discussioncomment-13024179) · 2025-05-03T14:07:42Z

I agree with your perspective—supporting too many third-party middleware does require substantial effort. While I don't have exact statistics, I believe there is still a significant number of existing users using Apollo as their configuration center, particularly those with Java-based tech stacks. During their transition (e.g., migrating from Dubbo Java to Dubbo Go), Apollo support would help reduce migration costs. Even if they eventually switch to another configuration center, this would still be a gradual process. Therefore, I believe Apollo support in `dubbogo` would be highly valuable for such users. I’d be very willing to contribute this part of the code, if you also think it would be valuable.

#### 回复 1.2 · AlexStocks

[永久链接](https://github.com/apache/dubbo-go/discussions/2857#discussioncomment-13027700) · 2025-05-04T01:55:16Z

 @xuzhijvn If so, your PR and contribution will be welcome. Thank you again in the name of dubbogo community.

#### 回复 1.3 · xuzhijvn

[永久链接](https://github.com/apache/dubbo-go/discussions/2857#discussioncomment-13033987) · 2025-05-05T00:14:16Z

Roger that. I'll submit it shortly. Please let me know if you have any suggestions.

#### 回复 1.4 · AlexStocks

[永久链接](https://github.com/apache/dubbo-go/discussions/2857#discussioncomment-13036830) · 2025-05-05T09:13:12Z

> Roger that. I'll submit it shortly. Please let me know if you have any suggestions.

Just do it. Thx agagin.
