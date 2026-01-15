from __future__ import annotations

import csv
from pathlib import Path
from typing import Dict, List


OUTPUT_FIELDS = ["nome", "conta", "cartao", "mensagem"]


def load_rows_to_csv(rows: List[Dict[str, str]], output_path: Path) -> None:
    """
    Load: salva o resultado do ETL em um CSV (cria pasta se necessário).
    """
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=OUTPUT_FIELDS)
        writer.writeheader()
        writer.writerows(rows)
