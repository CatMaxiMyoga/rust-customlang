# llvm/program.py
from typing import Any

from llvmlite import ir

from ..types import Program
from ..utils import error, unreachable


def program(ast: Program) -> ir.Module:
    error("Not yet implemented")
