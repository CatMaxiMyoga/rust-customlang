# types/expressions.py
import typing
from dataclasses import dataclass

type Expression = (
    ELiteral | EIdentifier | EBinary | EUnary | ECall | EMemberAccess | ESelf_
)


@dataclass(frozen=True, slots=True)
class Integer:
    value: int


@dataclass(frozen=True, slots=True)
class Float:
    value: float


@dataclass(frozen=True, slots=True)
class String:
    value: str


@dataclass(frozen=True, slots=True)
class Boolean:
    value: bool


type Literal = Integer | Float | String | Boolean


@dataclass(frozen=True, slots=True)
class ELiteral:
    value: Literal


@dataclass(frozen=True, slots=True)
class EIdentifier:
    value: str


type BinaryOperator = typing.Literal[
    "Add",
    "Subtract",
    "Multiply",
    "Divide",
    "Equals",
    "NotEquals",
    "LessThan",
    "GreaterThan",
    "LessThanOrEqual",
    "GreaterThanOrEqual",
    "And",
    "Or",
]


@dataclass(frozen=True, slots=True)
class EBinary:
    left: Expression
    op: BinaryOperator
    right: Expression


type UnaryOperator = typing.Literal["Not"]


@dataclass(frozen=True, slots=True)
class EUnary:
    operator: UnaryOperator
    operand: Expression


@dataclass(frozen=True, slots=True)
class ECall:
    callee: Expression
    arguments: list[Expression]


@dataclass(frozen=True, slots=True)
class EMemberAccess:
    object: Expression
    member: str


@dataclass(frozen=True, slots=True)
class ESelf_:
    pass


__all__ = [
    "Integer",
    "Float",
    "String",
    "Boolean",
    "Literal",
    "ELiteral",
    "EIdentifier",
    "BinaryOperator",
    "EBinary",
    "UnaryOperator",
    "EUnary",
    "ECall",
    "EMemberAccess",
    "ESelf_",
]
