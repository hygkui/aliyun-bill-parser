# Aliyun Bill Parser Skill

Codex skill for parsing Aliyun or Bailian billing CSV exports and summarizing costs by model.

## Repository Layout

```text
aliyun-bill-parser-repo/
├── LICENSE
├── README.md
├── .gitignore
└── aliyun-bill-parser/
    ├── SKILL.md
    ├── agents/
    ├── references/
    └── scripts/
```

## Included Skill

- `aliyun-bill-parser`: Parse `*_consumedetailbillv2.csv` files and aggregate `应付金额（含税）` by model.

## Local Test

```powershell
py -3 .\aliyun-bill-parser\scripts\parse_bill.py path\to\bill.csv
py -3 .\aliyun-bill-parser\scripts\parse_bill.py path\to\bill.csv --include-zero
```

## Publish

1. Create a new GitHub repository.
2. Push the contents of this directory.
3. Submit the repository URL to a skill directory site such as SkillsHunt.

## Notes

- Do not commit private bill CSV exports.
- Keep the skill folder itself minimal; repository-level docs stay at the root.
