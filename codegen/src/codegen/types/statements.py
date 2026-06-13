# types/statements.py
from dataclasses import dataclass
from typing import Optional

from .expressions import Expression

type Statement = (
    SVariableDeclaration
    | SFieldDeclaration
    | SAssignment
    | SFunctionDeclaration
    | SClassDeclaration
    | SMethodDeclaration
    | SIf
    | SWhile
    | SReturn
    | SExpression
)

type Type = str  # Semantic type for now


@dataclass(frozen=True, slots=True)
class SVariableDeclaration:
    type_: Type
    name: str
    value: Optional[Expression]


@dataclass(frozen=True, slots=True)
class SFieldDeclaration:
    type_: Type
    name: str
    value: Optional[Expression]
    static_: bool


@dataclass(frozen=True, slots=True)
class SAssignment:
    assignee: Expression
    value: Expression


@dataclass(frozen=True, slots=True)
class SFunctionDeclaration:
    return_type: Type
    name: str
    parameters: list[tuple[Type, str]]
    body: list[
        SVariableDeclaration | SAssignment | SIf | SWhile | SReturn | SExpression
    ]


@dataclass(frozen=True, slots=True)
class SClassDeclaration:
    name: str
    body: list[SFieldDeclaration | SMethodDeclaration]


@dataclass(frozen=True, slots=True)
class SMethodDeclaration:
    return_type: Type
    name: str
    parameters: list[tuple[Type, str]]
    body: list[
        SVariableDeclaration | SAssignment | SIf | SWhile | SReturn | SExpression
    ]
    static_: bool


@dataclass(frozen=True, slots=True)
class SIf:
    conditional_branches: list[tuple[Expression, list[Statement]]]
    else_branch: Optional[list[Statement]]


@dataclass(frozen=True, slots=True)
class SWhile:
    condition: Expression
    body: list[Statement]


@dataclass(frozen=True, slots=True)
class SReturn:
    value: Optional[Expression]


@dataclass(frozen=True, slots=True)
class SExpression:
    value: Expression


__all__ = [
    "Statement",
    "Type",
    "SVariableDeclaration",
    "SFieldDeclaration",
    "SAssignment",
    "SFunctionDeclaration",
    "SClassDeclaration",
    "SMethodDeclaration",
    "SIf",
    "SWhile",
    "SReturn",
    "SExpression",
]
