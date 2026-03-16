import argparse
import csv
from collections import defaultdict
from pathlib import Path


DEFAULT_CSV_PATTERN = "*_consumedetailbillv2.csv"
INSTANCE_ID_COLUMN = "\u8d44\u6e90\u4fe1\u606f/\u5b9e\u4f8bID\uff08\u51fa\u8d26\u7c92\u5ea6\uff09"
AMOUNT_COLUMN = "\u5e94\u4ed8\u4fe1\u606f/\u5e94\u4ed8\u91d1\u989d\uff08\u542b\u7a0e\uff09"


def find_default_csv() -> Path:
    matches = sorted(Path(".").glob(DEFAULT_CSV_PATTERN))
    if not matches:
        raise FileNotFoundError(
            "\u672a\u627e\u5230\u9ed8\u8ba4\u8d26\u5355 CSV \u6587\u4ef6\uff0c"
            f"\u5f53\u524d\u76ee\u5f55\u4e0b\u9700\u8981\u5b58\u5728 {DEFAULT_CSV_PATTERN!r}"
        )
    return matches[0]


def extract_model_name(instance_id: str) -> str | None:
    parts = instance_id.split(";")
    if len(parts) < 3:
        return None
    model_name = parts[2].strip()
    return model_name or None


def parse_bill(csv_path: Path) -> tuple[dict[str, float], int]:
    model_costs: defaultdict[str, float] = defaultdict(float)
    parsed_rows = 0

    with csv_path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        fieldnames = reader.fieldnames or []
        missing_columns = [
            column
            for column in (INSTANCE_ID_COLUMN, AMOUNT_COLUMN)
            if column not in fieldnames
        ]
        if missing_columns:
            raise KeyError(
                "CSV \u7f3a\u5c11\u5fc5\u8981\u5b57\u6bb5: " + ", ".join(missing_columns)
            )

        for row in reader:
            instance_id = (row.get(INSTANCE_ID_COLUMN) or "").strip()
            amount_text = (row.get(AMOUNT_COLUMN) or "0").strip()
            if not instance_id:
                continue

            model_name = extract_model_name(instance_id)
            if not model_name:
                continue

            try:
                amount = float(amount_text or "0")
            except ValueError as exc:
                raise ValueError(
                    "\u65e0\u6cd5\u89e3\u6790\u91d1\u989d "
                    f"{amount_text!r}\uff0c\u5b9e\u4f8b ID: {instance_id!r}"
                ) from exc

            model_costs[model_name] += amount
            parsed_rows += 1

    return dict(model_costs), parsed_rows


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="\u6309\u6a21\u578b\u7edf\u8ba1\u963f\u91cc\u4e91\u767e\u70bc\u8d26\u5355\u8d39\u7528"
    )
    parser.add_argument(
        "csv_file",
        nargs="?",
        help="\u8981\u89e3\u6790\u7684 CSV \u6587\u4ef6\u8def\u5f84\uff1b\u4e0d\u4f20\u65f6\u81ea\u52a8\u67e5\u627e\u5f53\u524d\u76ee\u5f55\u4e0b\u7684\u8d26\u5355\u6587\u4ef6",
    )
    parser.add_argument(
        "--include-zero",
        action="store_true",
        help="\u8f93\u51fa\u603b\u8d39\u7528\u4e3a 0 \u7684\u6a21\u578b",
    )
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    csv_path = Path(args.csv_file) if args.csv_file else find_default_csv()
    if not csv_path.exists():
        raise FileNotFoundError(f"\u6587\u4ef6\u4e0d\u5b58\u5728: {csv_path}")

    model_costs, parsed_rows = parse_bill(csv_path)
    items = sorted(model_costs.items(), key=lambda item: (-item[1], item[0]))

    print(f"\u8d26\u5355\u6587\u4ef6: {csv_path}")
    print(f"\u5df2\u89e3\u6790\u8bb0\u5f55\u6570: {parsed_rows}")
    print("\u6309\u6a21\u578b\u7edf\u8ba1\u8d39\u7528:")

    printed = 0
    for model_name, total in items:
        if total == 0 and not args.include_zero:
            continue
        print(f"{model_name}: {total:.4f} \u5143")
        printed += 1

    if printed == 0:
        print("(\u6ca1\u6709\u975e\u96f6\u8d39\u7528\u8bb0\u5f55)")

    total_all = sum(model_costs.values())
    print(f"\n\u603b\u8ba1: {total_all:.4f} \u5143")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
