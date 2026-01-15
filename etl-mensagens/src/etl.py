from __future__ import annotations

import argparse
from pathlib import Path

from .extract import extract_users_from_csv
from .transform import transform_users_to_rows
from .load import load_rows_to_csv


def run_pipeline(input_csv: Path, output_csv: Path) -> None:
    # Extract
    users = extract_users_from_csv(input_csv)

    # Transform
    rows = transform_users_to_rows(users)

    # Load
    load_rows_to_csv(rows, output_csv)

    print("✅ ETL concluído com sucesso!")
    print(f"   Entrada: {input_csv} ({len(users)} usuários)")
    print(f"   Saída:   {output_csv} ({len(rows)} mensagens)")


def build_arg_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="ETL: gera mensagens personalizadas a partir de um CSV.")
    p.add_argument(
        "--input",
        type=Path,
        default=Path("data/input_users.csv"),
        help="Caminho do CSV de entrada (default: data/input_users.csv)",
    )
    p.add_argument(
        "--output",
        type=Path,
        default=Path("data/output_messages.csv"),
        help="Caminho do CSV de saída (default: data/output_messages.csv)",
    )
    return p


def main() -> None:
    args = build_arg_parser().parse_args()
    run_pipeline(args.input, args.output)


if __name__ == "__main__":
    main()
