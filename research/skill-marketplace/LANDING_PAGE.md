# Skill Hub: Landing page copy

*Self-explanatory internal landing page. Replace "Skill Hub" and `[Firm]` with your own names. Section order = page order. Kept in line with PLAYBOOK.md v0.2. "Sign in with SSO" is the full-product experience (Phase 3); during the pilot, sign-in is the existing Git host SSO and the catalog is a static page.*

---

## 1. Hero
**Headline:** Your colleagues' best AI workflows, one click away.
**Subhead:** Skill Hub is [Firm]'s internal marketplace for AI skills. Find a proven, reviewed skill, install it into the AI tool you already use, and share your own with everyone.
**Primary button:** Sign in with [Firm] SSO
**Secondary button:** Watch the 60-second tour ▶
**Trust strip:** Company sign-in only · Every skill human-reviewed · Works with Claude, Copilot, Cursor, ChatGPT, Gemini and more

---

## 2. What is a skill?
A **skill** is a short, reusable set of instructions (and sometimes helper files) that teaches your AI assistant to do one job well, the way your best colleague does it.
- *"Turn meeting notes into an action-item email"*
- *"Review a pull request against our coding standards"*
- *"Draft a weekly status report from my tickets"*

---

## 3. How it works (3 steps)
| 1. Find | 2. Install | 3. Use |
|---|---|---|
| Search by task, team or tool. Every skill shows its owner, version, rating and review badge. | Click **Install** and copy one command, or add it straight from your IDE. | Ask your AI assistant as usual. It now knows the skill. |

---

## 4. Browse and install
- **Search** in plain language: "prepare a release checklist".
- **Filters:** team · category · AI tool · rating · recently updated · starter packs.
- **Skill page shows:** what it does, example output, owner and backup owner, version and changelog, **Reviewed ✓** badge, tools it is allowed to use, ratings and reviews, install count.
- **Install options:**
  - CLI: `skillhub install <skill-name>` (or `npx skills add <internal-url>`)
  - IDE / agent: the CLI puts the skill in the folder your AI tool reads (for example `.claude/skills` or `.agents/skills`)
  - Starter packs: one install for your role's essentials
  - **Install modes:** most skills are *Available* (you choose). Some team essentials are *Default-on* (installed for you, and you can switch them off). A few approved baseline skills may be *Required* by policy.
- **Updates:** `skillhub update` keeps you on the latest approved version. We notify you if a skill you use is updated or withdrawn.

---

## 5. Publish your skill
**Headline:** Built something that saves you an hour a week? Share it, and it saves the whole firm thousands.
1. **Start from a template:** click *New skill* or upload a folder with a SKILL.md.
2. **Describe it:** name, one-line purpose, team, who should see it, and which tools it needs.
3. **Automatic checks run on every submission:** format, secrets, personal data, unsafe commands, hidden instructions, scripts and network calls, and changes to the tools the skill asks for. Anything that fails is blocked and you see exactly what to fix.
4. **Human review:** a domain reviewer and a security reviewer check it (target: within 3 working days).
5. **Published:** colleagues can find and install it. You see installs, ratings and feedback on your author dashboard.

**Two-person rule:** a skill that includes scripts or tools needs two reviewers.

**Tips:** keep it to one job · give a clear example · ask only for the tools you need · never include passwords, customer data or confidential details.

---

## 6. Rate, give feedback and improve
- ⭐ **Rate** any skill you've installed, and tick *"Worked for me"*.
- 💬 **Review:** tell others when it's useful and when it isn't.
- 🐞 **Report a problem:** goes straight to the owner.
- ✏️ **Suggest an edit:** propose an improvement; the owner reviews and ships a new version.
- 🔁 **New versions** are re-checked and re-reviewed before they reach you. Each version is frozen when approved, so a later change can't slip in unnoticed.
- 🏆 **Recognition:** top skills and authors are featured monthly.

---

## 7. Trust and safety
- **Hosted inside [Firm].** Skills live in [Firm]'s own Git and catalog, and stay usable if any one AI vendor changes its platform.
- **Company sign-in only.** You see only the skills you're allowed to see.
- **Nothing goes live without people.** Automated checks first, then named domain and security reviewers, then approval.
- **Locked versions.** What you install is exactly what was reviewed (verified by fingerprint).
- **Least privilege.** Each skill declares the tools it may use; reviewers check that it needs them.
- **Fast recall.** A risky version can be withdrawn instantly, and installers are notified.
- **Privacy.** We count installs and ratings. We never record your prompts or your work.
- **Public skills** from the internet are not installable here unless they pass the same review.

---

## 8. FAQ
**Who can use Skill Hub?** Every employee with a [Firm] account. Contractors and guests only if your admin allows it.
**Which AI tools does it work with?** Any tool that supports the open Agent Skills format, including Claude, GitHub Copilot, Cursor, Codex/ChatGPT and Gemini. Check the "Works with" tags on each skill.
**Do I need admin rights to install?** No. Skills install into your user folder.
**Can I publish if I'm not a developer?** Yes. A skill can be plain written instructions. Use the web template.
**How long does review take?** Usually within 3 working days. Simple text-only skills get a fast lane.
**Who owns a skill I publish?** Work-created skills belong to [Firm]; you are credited as author and owner.
**Can I keep a skill to my team only?** Yes. Choose *Team* or *Restricted* visibility.
**What if a skill gives wrong results?** Report it from the skill page. The owner is notified and the rating shows it.
**What if I leave or change teams?** Ownership transfers to your backup owner or team.
**Is my usage tracked?** Only installs, ratings and opt-in usage counts. Never your prompts or content.
**Can I add skills from public marketplaces?** Not directly. Public skills have been found with malware and hidden instructions, so anything external must pass the same checks and review first.
**What can go into a skill?** Internal or public information only. No passwords, personal data or customer data. Skills can be limited to your team if needed.
**Where do I get help?** #skill-hub channel · weekly office hours · your department champion.

---

## 9. Footer call to action
**Find one skill today. Share one skill this month.**
[Sign in with SSO] · [Watch the videos] · [Read the author guide] · [Contact the Skill Hub team]
