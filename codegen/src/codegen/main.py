import json
import sys
from typing import Any

import jsonschema
from icecream import ic

from codegen.types import Program, parse_program

from . import utils

ERROR: object = object()


def main() -> None:
    stdin: str = sys.stdin.read()
    ast: dict[str, Any] = json.loads(stdin)

    with open("ast.schema.json", "r") as f:
        schema: dict[str, Any] = json.load(f)

    try:
        jsonschema.validate(instance=ast, schema=schema)
        print("AST validation successful")
    except jsonschema.ValidationError as e:
        utils.error(f"Error: AST validation failed - {e.message}")

    prog: Program = parse_program(ast)
    ic(prog)
