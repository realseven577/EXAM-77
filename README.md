# EXAM-77

[English](#english) · [简体中文](#简体中文) · [MIT License](LICENSE)

## English

**Turn lecture slides into a printable open-book exam guide you can navigate even when the instructor rephrases a question.**

EXAM-77 is a Codex skill written in Chinese. Invoke it with `$open-book-exam`. It draws on your instructor’s slides, handouts, class exercises, and past exams to prepare definitions, answers that connect topics across chapters, method comparisons, derivations, and worked problems. Each key answer points back to the original slide or page so you can check it.

### What you take into the exam

Print **one self-contained handbook**. EXAM-77 checks each source page, then brings related material together under the question it answers. A definition, the instructor’s notation, a plain-language explanation and a worked example can sit together even when they come from different lectures. Variations show which steps change when the givens change.

- Start with the question in your own words. The opening page, topic list and question index point to the answer page. Use the last page to look up a symbol, known quantity or case clue.
- The default layout uses two columns on double-sided A4 paper. Essential diagrams stay next to the explanation. Dense tables and long equations can span both columns. The course determines the page count.
- Keep the slide-to-page map and unresolved questions in a separate offline file. All data needed to solve the problems stay in the printed book.

### Installation

1. On the repository home page, choose **Code → Download ZIP** and extract the archive.
2. Copy the entire `open-book-exam` folder into `~/.codex/skills/`. If you have set `CODEX_HOME`, use the `skills` folder under that directory instead.
3. Check that the skill file is at `skills/open-book-exam/SKILL.md`. Start a new Codex conversation and type `$open-book-exam`.

### Getting started

Put your course materials in a folder Codex can read. Adapt this prompt to your exam.

> Use $open-book-exam to prepare a printable guide for my open-book exam. All the slides are in the “Course materials” folder. The instructor highlighted the last lecture as the focus of our review. Most questions will require written answers, with a few calculations. I’m new to the material, so keep the exact theorem statements, notation, and units from the slides. Format the guide for double-sided A4 printing. Then write fresh questions using only the original slides and try answering them using the printed table of contents and page references. Ask me before adding material beyond the course or leaving anything out.

If you already have a guide, you can ask for a review on its own.

> Use $open-book-exam to check my existing guide against the original slides. Write questions from the slides before looking at the guide. Then try to find each answer as if you only had a printed copy. List any missing answers, the pages you visited in order, and specific fixes. Leave my files unchanged for now.

### Testing the guide on paper

**The question writer works from the original slides. The person testing the guide gets only the questions and the guide.** The tester follows the printed table of contents, page numbers, and cross-references without using full-text search. Only after writing an answer does the tester consult the grading criteria.

| What to check | A common problem | How to fix it |
| --- | --- | --- |
| Can you find the answer? | The question uses everyday language, but the index lists only technical terms. | Add common phrasings and synonyms that point to the answer page. |
| Can you answer in full? | The strengths and weaknesses of two methods are scattered across chapters. | Compare both methods side by side using the same criteria, then give a complete sample answer. |
| Does the answer match the slides? | A derivation changes subscripts or units, making it easy to substitute the wrong values. | Restore the original equation and show conversions and intermediate steps separately. |

After filling any gaps, test again with questions held back from the first round. If the same person has to write the questions and test the guide, the report explains how the review was conducted. Labels distinguish direct quotations from the slides, summaries of course material, explanatory notes, and extensions beyond the syllabus.

### Repository contents

- [Skill instructions](open-book-exam/SKILL.md)
- [How to check a guide against the original slides](open-book-exam/references/reverse-check.md)
- [Worked examples and navigation in print](open-book-exam/references/answer-and-print.md)
- [Optional audit script](open-book-exam/scripts/audit.py) and [input format and examples](open-book-exam/references/audit-format.md)

The optional script uses only the Python 3.9+ standard library. It can export a question sheet without answers and flag unmapped pages, untested questions, and recorded failures. You still need to check the answers against the original slides for accuracy.

This repository contains the skill and its documentation. It includes no course materials. Follow your instructor’s rules for open-book exams.

---

## 简体中文

[返回英文版](#english)

**把老师的课件整理成能在考场上按题意翻阅的开卷手册。**

EXAM-77 是一个中文 Codex 技能，调用名为 `$open-book-exam`。它从教师的原始 PPT、讲义、课堂练习和往年题出发，整理名词解释、跨章论述、方法比较、推导和计算题。每个重要答案都能回到课件原页核对。

### 考场带什么

默认只需打印**一本能独立作答的手册**。EXAM-77 逐页核对课件，再把分散在不同讲次的相关内容归到同一个问题下。先给可落笔的答案，再解释前置知识、符号与思路，配上课堂原题、分步解析和条件变化后的解法。

- 首页按题意速查，书前按知识点、题型和常见问法直达答案页，末页按符号、已知量或案例线索反查。
- 默认 A4 双面、紧凑双栏、黑体题干、小号楷体正文。保留解题所需的原图局部，密集表格和长公式可在同页跨栏放大。篇幅由课程内容决定。
- 原页对照、核对记录和待查问题另存为离线电子附件。作答所需的数据、图表和解法都留在纸本里。

### 安装

1. 在仓库首页选择 **Code → Download ZIP**，解压下载的文件。
2. 将其中的 `open-book-exam` 文件夹完整复制到 `~/.codex/skills/`。若已设置 `CODEX_HOME`，请使用该目录下的 `skills` 文件夹。
3. 确认文件路径为 `skills/open-book-exam/SKILL.md`。打开新的 Codex 对话，输入 `$open-book-exam` 调用。

### 第一次使用

把课件放在 Codex 可以读取的文件夹里，按自己的考试情况修改下面这段话。

> 使用 $open-book-exam 整理这门课的开卷资料。全部课件在「课程资料」文件夹，最后一讲是老师划的重点。考试以问答为主，也有计算题。我刚开始学，请保留课件里的定理原文、符号和单位，按 A4 双面打印设计。完成后从原始课件独立出题，用纸质目录试翻。拓展或删减前先问我。

已经有手册时，可以只做检查。

> 使用 $open-book-exam 对照原始 PPT 检查现有手册。先独立出题，再试翻。列出缺失的答案、实际翻页路径和具体修改建议，暂时不要改文件。

### 怎样检查手册是否好用

**出题者先看原始课件，试翻者只拿题干和手册。** 试翻时沿印刷目录、页码和正文互引查找，不使用全文搜索。写完答案后再打开评分依据，分开核对三个问题。

| 检查项 | 典型问题 | 修改方式 |
| --- | --- | --- |
| 能否定位 | 老师换个问法，目录里只剩专业术语 | 增加题干关键词、别名和反向索引 |
| 能否答完整 | 讲过两种方法，优缺点却散落在不同章节 | 归纳成一张同维度比较表，配一段完整回答 |
| 是否符合课件 | 推导更换了角标或单位，代入时容易混淆 | 恢复原式，在旁边单列换算和补充步骤 |

遇到漏项，先补齐再用预留的新题复测。若无法隔离出题与试翻，报告会注明实际采用的复核方式。课件原文、课内归纳、辅助理解和课外拓展分别标记，方便读者判断依据。

### 仓库内容

- [技能入口](open-book-exam/SKILL.md)
- [从原始课件反向检查](open-book-exam/references/reverse-check.md)
- [题例与纸质查阅设计](open-book-exam/references/answer-and-print.md)
- [可选核对工具](open-book-exam/scripts/audit.py)及[输入格式和示例](open-book-exam/references/audit-format.md)

核对工具使用 Python 3.9 或更新版本的标准库，可以导出只含题干的试题并检查漏页、漏测和已登记的失败项。答案是否正确仍需对照原课件判断。

仓库只提供技能和使用说明，不包含课程资料。请按所在课程的开卷规则使用。
