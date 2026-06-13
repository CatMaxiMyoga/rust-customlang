# llvm/expressions.py
from typing import Any

from llvmlite import ir


def literal(ctx: ir.Context, ast: dict[str, Any]) -> ir.Value: ...


def identifier(ctx: ir.Context, ast: dict[str, Any]) -> ir.Value: ...


def binary(ctx: ir.Context, ast: dict[str, Any]) -> ir.Value: ...


def unary(ctx: ir.Context, ast: dict[str, Any]) -> ir.Value: ...


def call(ctx: ir.Context, ast: dict[str, Any]) -> ir.Value: ...


...
