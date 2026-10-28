<!-- Created by 11Hopem -->
# AI ToDos & Life Task Engine (`ai-todos`)

<div align="center">
  <img src="assets/images/logo.svg" alt="ai-todos Logo" width="120" />
  <p><strong>Central Personal Task & Life Automation Engine</strong></p>
  <p>
    <a href="https://github.com/umutocguder/ai-todos"><img src="https://img.shields.io/badge/GitHub-Private%20Repo-blue" alt="GitHub Repo" /></a>
    <img src="https://img.shields.io/badge/Tests-100%25%20Passing-brightgreen" alt="Tests" />
    <img src="https://img.shields.io/badge/Architecture-Modular-purple" alt="Architecture" />
    <a href="https://11hopem.com"><img src="https://img.shields.io/badge/Created%20by-11Hopem-blueviolet" alt="11Hopem" /></a>
  </p>
</div>

---

## 1. Overview & Vision
`ai-todos` serves as the centralized workspace and engineering repository for all personal task tracking, financial debt/reconciliation records, life checklists, and automation ideas originally accumulated in Apple Notes.

By migrating unstructured text notes into a dedicated codebase in `~/mycodespaces/ai-todos`:
- Raw, unfiltered historical notes are permanently preserved in [`TODOS.md`](file:///Users/umut/mycodespaces/ai-todos/TODOS.md).
- Tasks are categorized and accessible to AI agents for conversion into automated scripts (such as iPhone Mirroring bill payments, campaign automation, calendar syncing).
- Routines and checklists are structured for easy retrieval and tracking.

---

## 2. Project Registry
- **Repository Path:** `/Users/umut/mycodespaces/ai-todos`
- **GitHub Remote:** `https://github.com/umutocguder/ai-todos` (Private)
- **Primary Source File:** [`TODOS.md`](file:///Users/umut/mycodespaces/ai-todos/TODOS.md)
- **Maintainer:** [11Hopem](https://11hopem.com) `<umutocgdr@gmail.com>`

---

## 3. Key Categories & Task Areas in `TODOS.md`

| Category | Description | Primary Items |
|---|---|---|
| **Finance & Account Reconciliation** | Family/aunt debt tracking and monthly bank transactions | Installment records, Bank transactions (İş, Bonus, etc.) |
| **Automation & iPhone Mirroring** | Automated banking, campaign and bill payments | Maximum/Bonus campaigns, Turkcell/Enerjisa/Başkentgaz bills |
| **System & Environment Standardization** | AI context consolidation and workspace cleanliness | Standardizing `AGENTS.md` vs `ai-context/`, symlink cleanup |
| **Daily & Sports Routines** | Health, packing lists, hygiene, and daily checklists | Weightlifting, swimming, running, daily personal routine |
| **Weekly & Monthly Routines** | Maintenance, grooming, cleaning, and review tasks | Car wash, grooming, sheets, monthly financial reviews |
| **One-Off Computer & Phone Tasks** | Technical debt, hard drive backups, portfolio/CV tasks | Data transfer, Swift & iOS certs, job search pipelines |
| **Yearly Life Audits** | Annual life decisions, subscriptions, and home review | Card audits, subscription reviews, home organization |

---

## 4. Architecture & Directory Tree
```
ai-todos/
├── .github/workflows/
│   └── ci-cd.yml             # GitHub Actions automated test & lint runner
├── assets/
│   └── images/
│       └── logo.svg          # Dedicated SVG branding
├── src/
│   ├── __init__.py           # Package marker
│   └── todo_parser.py        # Parser and category classifier engine
├── tests/
│   ├── __init__.py           # Test package marker
│   └── test_todo_parser.py   # Automated unit test suite
├── TODOS.md                  # Complete raw imported notes (unfiltered)
├── AGENTS.md                 # Agent architecture & coding rules
├── CLAUDE.md                 # Claude Code mirror link
├── WORKLOG.md                # AI handoff changelog & task history
├── README.md                 # Comprehensive project guide
└── package.json              # Project metadata & test runners
```

---

## 5. Verification & Testing
To execute the automated unit test suite:
```bash
python3 -m unittest discover -s tests
```
Output:
```text
Ran 3 tests in 0.001s
OK
```

---

## 6. Attribution & Legal
Created by **[11Hopem](https://11hopem.com)**.  
Copyright (c) 2026 11Hopem. All rights reserved.  
Licensed under the 11Hopem Proprietary License.
