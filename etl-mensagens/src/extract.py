from __future__ import annotations

import csv
from pathlib import Path
from typing import List

from .models import User


REQUIRED_COLS = {"nome", "conta", "cartao"}


def extract_users_from_csv(input_path: Path) -> List[User]:
    """
    Extract: lê usuários a partir de um CSV com colunas:
    nome, conta, cartao
    """
    if not input_path.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {input_path}")

    users: List[User] = []
    with input_path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)

        fieldnames = set(reader.fieldnames or [])
        missing = REQUIRED_COLS - fieldnames
        if missing:
            raise ValueError(
                f"CSV inválido. Faltando colunas: {sorted(missing)}. "
                f"Encontrei: {sorted(fieldnames)}"
            )

        for i, row in enumerate(reader, start=2):  # start=2 por causa do header
            nome = (row.get("nome") or "").strip()
            conta = (row.get("conta") or "").strip()
            cartao = (row.get("cartao") or "").strip()

            if not nome or not conta or not cartao:
                raise ValueError(f"Linha {i} inválida (campos vazios): {row}")

            users.append(User(nome=nome, conta=conta, cartao=cartao))

    return users
