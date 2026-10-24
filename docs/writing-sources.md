# 写作技能的参考与取舍

2026-10-24 检索 Skills Directory 后，直接阅读以下上游源文件。
选择依据是对技术读者的帮助；安装量不作为质量证明。这里是方法评估，
仓库中的 `write-docs` 为重新编写的技术写作流程。

| 来源 | 有用的部分 | 本集合的取舍 |
| --- | --- | --- |
| [Anthropic doc-coauthoring](https://github.com/anthropics/skills/blob/main/skills/doc-coauthoring/SKILL.md) | 先确定读者与用途；用不带作者背景的读者检查文档。 | 大文档可采用 reader check；不默认引入多轮问答、逐节确认或额外 agent。 |
| [obra writing-clearly-and-concisely](https://github.com/obra/the-elements-of-style/blob/master/skills/writing-clearly-and-concisely/SKILL.md) | 具体表达、删去冗词、让相互关联的内容靠近。 | 采用写作原则；不在每次短修改中加载整本写作参考，也不自动分派 copyeditor。 |
| [blader humanizer](https://github.com/blader/humanizer/blob/main/SKILL.md) | 识别套路式开头、空泛重要性、重复结尾，并检查改写是否丢失事实。 | 可作 prose 编辑参考；技术文档保持中性，不增加人设、虚构体验或检测器承诺。 |

共同不足是：通用文风规则不能独立保证 API、单位、生命周期与失败语义
正确。因此 `write-docs` 把源码核对和改写前后含义比较放进同一流程。
技术术语、谨慎限定和真实反例应按需要保留，不因看起来“不够顺”而删除。

这三项适合参考或按需单独试用；默认使用一个整合后的 `write-docs`，避免
同一段文字被几套互相竞争的流程重复改写。较长设计稿才值得 reader check；
短 docstring 直接核对契约即可。后续独立引入上游原文时，应核对所选版本
及其许可。此次没有把这些外部技能的原文、附带书稿或工具代码复制进来。

上游许可检查：`humanizer` 的 [MIT notice](https://github.com/blader/humanizer/blob/main/LICENSE)
可直接读取；其余两个来源未在本次访问的入口找到足以给整包重新授权的
完整许可文本，因此仅参考方法，不将本集合标为它们的再发布版本。
