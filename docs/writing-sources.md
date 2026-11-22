# 写作技能的参考与取舍

2026-10-24 检索 Skills Directory 后，直接阅读以下上游源文件。
选择依据是对技术读者的帮助；安装量不作为质量证明。这里是方法评估，
仓库中的 `writing` 为重新编写的技术写作流程。

| 来源 | 有用的部分 | 本集合的取舍 |
| --- | --- | --- |
| [Anthropic doc-coauthoring](https://github.com/anthropics/skills/blob/main/skills/doc-coauthoring/SKILL.md) | 先确定读者与用途；用不带作者背景的读者检查文档。 | 大文档可采用 reader check；不默认引入多轮问答、逐节确认或额外 agent。 |
| [obra writing-clearly-and-concisely](https://github.com/obra/the-elements-of-style/blob/master/skills/writing-clearly-and-concisely/SKILL.md) | 具体表达、删去冗词、让相互关联的内容靠近。 | 采用写作原则；不在每次短修改中加载整本写作参考，也不自动分派 copyeditor。 |
| [blader humanizer](https://github.com/blader/humanizer/blob/main/SKILL.md) | 识别套路式开头、空泛重要性、重复结尾，并检查改写是否丢失事实。 | 可作 prose 编辑参考；技术文档保持中性，不增加人设、虚构体验或检测器承诺。 |

共同不足是：通用文风规则不能独立保证 API、单位、生命周期与失败语义
正确。因此 `writing` 把源码核对和改写前后含义比较放进同一流程。
技术术语、谨慎限定和真实反例应按需要保留，不因看起来“不够顺”而删除。

这三项适合参考或按需单独试用；默认使用一个整合后的 `writing`，避免
同一段文字被几套互相竞争的流程重复改写。较长设计稿才值得 reader check；
短 docstring 直接核对契约即可。后续独立引入上游原文时，应核对所选版本
及其许可。此次没有把这些外部技能的原文、附带书稿或工具代码复制进来。

成稿后的去 AI 味检查交给单独安装的外部技能。路由规则只写在
`skills/writing/SKILL.md`，安装命令在 `skills/writing/references/checkers.md`。
2026-11-21 读过各自的 SKILL.md 后由用户选定：

| 技能 | 用在 | 选它的理由 |
| --- | --- | --- |
| [lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone)（CC BY-NC 4.0） | 中文长文 | `detect.py` 加语义层判读，按整篇计数，先出报告等用户回复再改；规则来自 629 篇对照和 270 对配对复测。 |
| [humanizer](https://github.com/blader/humanizer) v4.0（MIT） | 英文其余文字 | 26 类 tell 按强度排序，弱 tell 要成簇才改；改后核对事实、数字和引用没有丢。仅英文词表；中文短文测试中没有比 writing 自带检查更好，所以中文短文不走它。 |
| [academic-humanizer](https://github.com/AIScientists-Dev/academic-humanizer) v0.3.3（MIT，基于 humanizer） | 英文论文 | claim 必须有数字、图或引用支撑，动词强度不超过证据；列出不该改的学术写法。 |
| [research-paper-writing](https://github.com/Master-cai/Research-Paper-Writing-Skills)（MIT，改编自彭思达的写作笔记） | 英文论文 | 一段一个 message、reverse outline、claim-evidence map；与 academic-humanizer 互相检查。用户反馈单独使用体感一般。 |

落选的有 sepia（中文依据偏台湾繁体新闻）、stop-slop（禁止 adverb 和被动语态，
与论文写法冲突），以及自带整套起草流程、会和 `writing` 抢同一份工作的论文
skill（Orchestra ml-paper-writing、SNL-UCSB paper-writing、K-Dense
scientific-writing）。这些技能都不复制进本集合，以便跟随上游更新并遵守各自许可。

上游许可检查：`humanizer` 的 [MIT notice](https://github.com/blader/humanizer/blob/main/LICENSE)
可直接读取；其余两个来源未在本次访问的入口找到足以给整包重新授权的
完整许可文本，因此仅参考方法，不将本集合标为它们的再发布版本。
