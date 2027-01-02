# Approvals

Record of the owner's approvals for changes to this library. Quotes are kept verbatim; summaries are in English. The full original record is in git history at commit `cc4e509`.

| Date | Owner's words | Approved scope |
| --- | --- | --- |
| 2026-11-17 21:45 | ok，那就按照你的建议执行吧，该开pr就开 | Light verification improvements to docs and templates in a new PR. No merge; issue #8 stays open. |
| 2026-11-17 22:10 | 按照你的建议做吧 | Fix install instructions for NAVIGATION.md placement on PR 13. |
| 2026-11-17 22:26 | 我看那个云端这两个skills的都已经跑完了是吧？然后咱们接下来该做哪一步？你就按照项目进度去推进吧。 | Continue independent acceptance testing. |
| 2026-12-04 01:38 | 那请你把你推荐可以借鉴他的这五条都写进我的 https://github.com/wisdom-km/agent-skills 里吧……写完也更新到我的本地共用 skills 的路径，并且附上使用指南 | Add the five checks and a manual routing test. IDs, tiers, and gates unchanged. |
| 2026-12-05 01:22 | 我想的就是，你把这套工作流集成到我的Agent Skills里。……它的UI设计就直接用那个古文STITCH。这样在做其他项目、做UI设计的时候，就会避免掉这个问题。 | Add `stitch-ui`, with Stitch as the default visual contract (superseded by v2: now opt-in). |
| 2026-12-06 15:23 | agent skills里的 stitch有两种方案。……你可以参考一下stitch官方文档去写 | Document both ways to obtain a Stitch design. |
| 2026-12-06 17:06 | OK，那你把这个主流的Agent，比如Cursor、Codex、Groq Builder、Claude Code这些，都写到咱们这个项目对应的Skills或Readme文档里吧。……你认为哪种方式更好？然后就按照你的建议去做就行了。 | Separate bilingual Stitch MCP setup guides. |
| 2026-12-20 21:58 | 请升级技能库仓库 https://github.com/wisdom-km/agent-skills ，把实战沉淀出的通用思维模型精准回写到技能体系中。……并同步到本机 `.agents`。 | Fold field lessons into four skills and add `llm-chat-harness`. |
| 2027-01-02 | “一定是通用的经验！！！通用的能力写入到agent skills里的！” “stitch ui的skills不用动，咱们没调用这个skills吧，其他的都按照你的建议推进” | Add three general specialist skills; only general lessons belong here. `stitch-ui` untouched. |
| 2027-01-02 | “A1到A10我都认可” “Stitch UI 不用动” | Add orchestration, entry point, and tests. `stitch-ui` untouched. |
| 2027-01-03 | “B1–B17 都同意。124都按照你的推荐。” “Skills的详细内容都要写成全英文，README保留中文和英文两版就可以了。” “保持Stitch不变” “对，你说的这两部分我都完全同意。” | v2 overhaul (B1-B17): plugin install, full routing, optional sync, risk-scaled gates, new capabilities. Keep skill names. English content with bilingual README. Add speed and size budgets with a 100x stretch pass, and implicit adaptation to the user. `stitch-ui` byte-identical. Four PRs, no auto-merge, no changes to other repos or local installs. |
| 2027-01-03 | “全部按照你的建议吧，图的内容需要再完善，像小白讲解咱们skills的卖点，解决他们什么痛点！使用svg图” | Add a beginner-friendly SVG overview of the workflow, benefits, and pain points to both READMEs, above the install section, in a PR. |
