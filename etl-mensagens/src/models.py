from __future__ import annotations
from dataclasses import dataclass


@dataclass(frozen=True)
class User:
    nome: str
    conta: str
    cartao: str
