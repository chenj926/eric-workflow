# 解释技能的依据与取舍

`explain-concise` 与 `explain-deep` 面向对话中的用户本人：前者让用户在
工作记忆范围内抓住要点而不丢掉影响决策的内容；后者找到用户真正没懂的地方，
讲到能用，并用追问检验。写给其他读者的文档仍用 `write-docs`。

## 为什么需要两个入口

AI 解释常见的两种失败方向相反：

- **过载**：按时间顺序叙述、列出所有细节、把关键限制埋在结尾，用户读完
  抓不住结论。`explain-concise` 先确定用途，再只保留答案、承重的少数想法、
  会改变决策的限制和证据状态，并说明省略了什么。
- **流畅但不懂**：讲得很顺，用户也说“懂了”，换一个情况就不会用。
  `explain-deep` 把“懂”定义成可观察的能力，先诊断缺口，再让用户自己预测、
  区分、迁移，记录不同题型中的表现和提示程度。一次对话不能证明长期掌握。

## 采用的依据

| 来源 | 有用的结论 | 在技能中的用法 |
| --- | --- | --- |
| Bastani et al., [Generative AI without guardrails can harm learning](https://doi.org/10.1073/pnas.2422633122), PNAS 2025 | 在该高中数学现场实验中，GPT Base 提高练习成绩，撤掉后考试成绩却相对对照组低约 17%，不是低 17 个百分点。GPT Tutor 缓解了这种损失，但该考试未显示它优于对照组。 | 辅导版本同时提供正确解答、教师提示和常见错误反馈，不能把结果归因于“多提问”。支持练习时保留独立尝试，不代表用户要求直接解释时也应强制测验。 |
| Kestin et al., [AI tutoring outperforms in-class active learning](https://pmc.ncbi.nlm.nih.gov/articles/PMC12179260/), Scientific Reports 2025 | 按教学原则设计的 AI tutor 在该课程实验中学得更多、用时更少。 | 支持“按教学方法设计的追问式辅导”值得做；不说明任意 AI 解释都有效。 |
| Google [LearnLM](https://blog.google/outreach-initiatives/education/google-learnlm-gemini-generative-ai/) 的五项原则 | 主动学习、管理认知负荷、适应学习者、激发好奇心、促进元认知。 | 作为设计清单参照；它是厂商的设计原则，不是独立实验结论。 |
| Rozenblit & Keil, [The misunderstood limits of folk science](https://cogdevlab.yale.edu/sites/default/files/files/rozenblit%20%26%20keil%20%202002.pdf), *Cognitive Science* 26(5), 2002 | 研究中的机制类知识理解自评，在尝试逐步解释后下降。 | 自评不足以证明能追踪机制；不要据此认定每位用户都存在同一种误解。 |
| Chi & Wylie, ICAP, *Educational Psychologist* 49(4), 2014 | 学习投入从被动、操作、建构到互动，预期学习效果递增。 | 追问让用户生成答案；回答后按用户的推理继续互动，而不是继续单向讲解。 |
| Sweller 等的认知负荷理论；Cowan, *Behavioral and Brain Sciences* 24(1), 2001 | 工作记忆容量有限，组块大小与条件、既有知识有关；与任务无关的内容可能增加负担。 | “顶层约四点”是编辑启发式，不是这项研究证明的段落数量上限。保留真正有用的概念和区别。 |
| Kalyuga, Ayres, Chandler & Sweller, [The expertise reversal effect](https://www.tandfonline.com/doi/abs/10.1207/S15326985EP3801_4), *Educational Psychologist* 38(1), 2003 | 对新手有效的指导对熟练者可能无效甚至有害。 | 两个技能都不重复讲用户已经展示掌握的内容。 |
| Schwartz & Bransford, [A time for telling](https://www.wright.edu/sites/www.wright.edu/files/uploads/2017/Feb/event/Schwartz_Bransford_1998_TimeForTelling.pdf), *Cognition and Instruction* 16(4), 1998 | 先接触对比案例、形成问题意识，之后的讲解更有效。 | “先讲需要”“对比案例只改变关键特征”。 |
| 反驳文本研究（Tippett 2010 综述；Danielson et al., [refutation text 元分析](https://ecrhub.org/publications/effectiveness-refutation-text-confronting-scientific-misconceptions-meta-analysis), *Educational Psychologist* 60(1)） | 研究汇总支持：针对科学误解，明确提出误解、反驳并解释的文本，相对普通说明文本平均有益。 | 对有证据的误解公平陈述错误模型，再给失败案例；文本研究的平均效果不能直接推广成 AI 对话或每个人的学习保证。 |

经典文献（Sweller 1988、Cowan 2001、Chi & Wylie 2014）按已知书目引用，本次
没有重新阅读全文；表中链接是本次检索核对过的入口。

## 取舍

- 不采用固定轮数、固定题量、打分或学习风格分类。完整解释完成、练习已满足
  当前用途、用户转向或继续追问价值很低时停止。
- 不把追问变成默认仪式。`explain-concise` 最多附一个检查问题，只在误解
  可能且代价高时使用；用户说“直接告诉我”时给出答案与理由。一次性深讲不
  强制自测；明确不要问题时，省去问题和练习。
- 内容正确先于讲法。`explain-deep` 先核对来源，复用 `deep-research-planning`
  已独立评估的结论、被否决的方案与反面证据，保留其状态；主题本身证据不足
  时说明是证据缺口，而不是把推测讲成事实。
- 独立评估只在已授权且有独立上下文时进行，并如实标注是否为自查。

这些来源支持设计方向，不证明这两个技能已经改善学习效果。行为检查见
[validation.md](validation.md) 与 [scenarios.md](../tests/scenarios.md)。
