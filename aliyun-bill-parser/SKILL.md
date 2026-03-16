---
name: aliyun-bill-parser
description: Parse Aliyun or Bailian billing CSV files and summarize costs by model. Use when the user asks to parse consumedetailbillv2 CSV files, analyze cloud bill exports, aggregate costs by model, inspect billing columns, export bill summaries, or troubleshoot bill parsing scripts.
---

# Aliyun Bill Parser

Use `scripts/parse_bill.py` instead of rewriting CSV parsing logic in the prompt.

## Workflow

1. Identify the target CSV file. Prefer an explicit path from the user; otherwise search the working directory for `*_consumedetailbillv2.csv`.
2. Run the parser script before editing code. Use an explicit path if the working directory does not contain the CSV file.
3. If parsing fails, inspect the CSV header and compare it against `references/csv-schema.md`.
4. Report the bill file used, parsed row count, per-model cost sorted descending, and total cost.
5. Use `--include-zero` only when the user explicitly wants zero-cost models included.
6. If the user asks for a different output shape such as JSON, Markdown tables, or exported files, extend the script instead of manually transforming rows in the response.

## Commands

Run with auto-detected CSV in the current working directory:

```powershell
py -3 path\to\aliyun-bill-parser\scripts\parse_bill.py
```

Run with an explicit CSV path:

```powershell
py -3 path\to\aliyun-bill-parser\scripts\parse_bill.py path\to\bill.csv
```

Include zero-cost models:

```powershell
py -3 path\to\aliyun-bill-parser\scripts\parse_bill.py --include-zero
```

## Output Expectations

- Show the total cost.
- Show per-model totals sorted descending by amount.
- State whether zero-cost models were included when relevant.
- Surface malformed CSV structure as a concrete error instead of guessing.

## References

- Read `references/csv-schema.md` when column names change or the instance ID format looks different.
