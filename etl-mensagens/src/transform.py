from __future__ import annotations

from datetime import date
from typing import Dict, Iterable, List

from .models import User


def generate_message(user: User) -> str:
    """
    Transform: gera mensagem personalizada (offline, sem IA).
    Mantém o projeto reprodutível e sem dependência externa.
    """
    today = date.today().isoformat()
    return (
        f"Olá, {user.nome}! 👋\n"
        f"Data: {today}\n\n"
        f"Sua conta {user.conta} está ativa e seu cartão {user.cartao} "
        f"está elegível para novas vantagens.\n"
        f"Dica: habilite notificações no app para não perder promoções."
    )


def transform_users_to_rows(users: Iterable[User]) -> List[Dict[str, str]]:
    """
    Converte Users em linhas (dict) para escrever no CSV de saída.
    """
    rows: List[Dict[str, str]] = []
    for u in users:
        rows.append(
            {
                "nome": u.nome,
                "conta": u.conta,
                "cartao": u.cartao,
                "mensagem": generate_message(u),
            }
        )
    return rows
