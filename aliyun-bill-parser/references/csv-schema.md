# CSV Schema

Use this reference only when the CSV structure changes or parsing fails due to missing columns.

## Required Columns

- `资源信息/实例ID（出账粒度）`
- `应付信息/应付金额（含税）`

## Instance ID Format

Expected example:

```text
3164330;llm-a7zcst80ke9i1pss;kimi-k2.5;output_token;;0
```

Parsing rule:

1. Split the instance ID string by `;`.
2. Use index `2` as the model name.
3. Ignore rows whose instance ID is empty or does not contain at least three segments.

## Encoding

- Expect `utf-8` or `utf-8-sig`.
- Open the CSV with `newline=""` when using Python `csv.DictReader`.

## Output Rule

- Aggregate costs by model using `应付信息/应付金额（含税）`.
- Sort output descending by total amount.
- Exclude zero-cost models unless the caller explicitly requests them.
