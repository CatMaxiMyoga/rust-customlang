# types/program.py
import typing
from dataclasses import dataclass, field
from typing import Any, Optional

from codegen.utils import error

from ..utils import cexpect, cexpecttyped, cget, cgettyped, check_type, unreachable
from .expressions import *
from .expressions import Expression
from .statements import *

type Data = dict[str, Any]
type TopLevelStmt = SClassDeclaration | SFunctionDeclaration
type ClassNodes = SFieldDeclaration | SMethodDeclaration
type FunctionNodes = SVariableDeclaration | SAssignment | SIf | SWhile | SReturn | SExpression
type NodeType = typing.Literal[
    "Add",
    "And",
    "Assignment",
    "Binary",
    "Boolean",
    "Call",
    "ClassDeclaration",
    "Divide",
    "Equals",
    "Expression",
    "FieldDeclaration",
    "Float",
    "FunctionDeclaration",
    "GreaterThan",
    "GreaterThanOrEqual",
    "Identifier",
    "If",
    "Integer",
    "LessThan",
    "LessThanOrEqual",
    "Literal",
    "MemberAccess",
    "MethodDeclaration",
    "Multiply",
    "Not",
    "NotEquals",
    "Or",
    "Program",
    "Return",
    "Self_",
    "Spanned",
    "String",
    "Subtract",
    "Unary",
    "VariableDeclaration",
    "While",
]


@dataclass(frozen=True, slots=True)
class Program:
    statements: list[TopLevelStmt]


def parse_program(data: Data) -> Program:
    """Convert validated JSON AST into a :class:`Program` instance"""
    stmts: list[Data] = cexpecttyped(data, "statements", list[Data])
    statements: list[TopLevelStmt] = [_parse_top_level_stmt(stmt) for stmt in stmts]
    return Program(statements)


def _unwrap_spanned(data: Data) -> Data:
    node_type: NodeType = cexpecttyped(data, "type", NodeType)

    if node_type == "Spanned":
        node: Data = cexpecttyped(data, "node", Data)
        return node
    return data


def _parse_top_level_stmt(data: Data) -> TopLevelStmt:
    data = _unwrap_spanned(data)
    node_type: NodeType = cexpecttyped(data, "type", NodeType)

    match node_type:
        case "ClassDeclaration":
            return _class_declaration(data)
        case "FunctionDeclaration":
            return _function_declaration(data)
        case _:
            unreachable()


def _class_declaration(data: Data) -> SClassDeclaration:
    data = cexpecttyped(data, "data", Data)
    name: str = cexpecttyped(data, "name", str)
    body_data: list[Data] = cexpecttyped(data, "body", list[Data])
    body: list[ClassNodes] = [_class_member(item) for item in body_data]
    return SClassDeclaration(name, body)


def _class_member(data: Data) -> ClassNodes:
    data = _unwrap_spanned(data)
    node_type: NodeType = cexpecttyped(data, "type", NodeType)

    match node_type:
        case "FieldDeclaration":
            return _field_declaration(data)
        case "MethodDeclaration":
            return _method_declaration(data)
        case _:
            unreachable()


def _field_declaration(data: Data) -> SFieldDeclaration:
    data = cexpecttyped(data, "data", Data)
    type_: str = cexpecttyped(data, "type_", str)
    name: str = cexpecttyped(data, "name", str)

    value_data = cexpecttyped(data, "value", Optional[Data])
    value: Optional[Expression] = None

    if value_data is not None:
        value = _expression(value_data)

    static_: bool = cexpecttyped(data, "static_", bool)

    return SFieldDeclaration(type_, name, value, static_)


def _method_declaration(data: Data) -> SMethodDeclaration:
    data = cexpecttyped(data, "data", Data)
    return_type: str = cexpecttyped(data, "return_type", str)
    name: str = cexpecttyped(data, "name", str)

    params_list: list[list[str]] = cexpecttyped(data, "parameters", list[list[str]])
    parameters: list[tuple[str, str]] = [
        (cexpecttyped(param, 0, str), cexpecttyped(param, 1, str))
        for param in params_list
    ]

    body_raw: list[Data] = cexpecttyped(data, "body", list[Data])
    body: list[FunctionNodes] = []

    for stmt_data in body_raw:
        stmt: Statement = _statement(stmt_data)

        if not check_type(stmt, FunctionNodes):
            unreachable()

        body_stmt: FunctionNodes = stmt  # type: ignore
        body.append(body_stmt)

    static_: bool = cexpecttyped(data, "static_", bool)

    return SMethodDeclaration(return_type, name, parameters, body, static_)


def _function_declaration(data: Data) -> SFunctionDeclaration:
    data = cexpecttyped(data, "data", Data)
    return_type: str = cexpecttyped(data, "return_type", str)
    name: str = cexpecttyped(data, "name", str)

    params_list: list[list[str]] = cexpecttyped(data, "parameters", list[list[str]])
    parameters: list[tuple[str, str]] = [
        (cexpecttyped(param, 0, str), cexpecttyped(param, 1, str))
        for param in params_list
    ]

    body_raw: list[Data] = cexpecttyped(data, "body", list[Data])
    body: list[FunctionNodes] = []
    for stmt_data in body_raw:
        stmt = _statement(stmt_data)
        body.append(stmt)  # type: ignore

    return SFunctionDeclaration(return_type, name, parameters, body)


def _statement(data: Data) -> Statement:
    data = _unwrap_spanned(data)
    node_type: NodeType = cexpecttyped(data, "type", NodeType)
    match node_type:
        case "VariableDeclaration":
            return _variable_declaration(data)
        case "Assignment":
            return _assignment(data)
        case "FunctionDeclaration":
            return _function_declaration(data)
        case "ClassDeclaration":
            return _class_declaration(data)
        case "If":
            return _if(data)
        case "While":
            return _while(data)
        case "Return":
            return _return(data)
        case "Expression":
            return _expression_stmt(data)
        case _:
            unreachable()


def _variable_declaration(data: Data) -> SVariableDeclaration:
    data = cexpecttyped(data, "data", Data)
    type_: str = cexpecttyped(data, "type_", str)
    name: str = cexpecttyped(data, "name", str)
    value_data: Optional[Data] = cexpecttyped(data, "value", Optional[Data])

    value: Optional[Expression] = None
    if value_data is not None:
        value = _expression(value_data)

    return SVariableDeclaration(type_, name, value)


def _assignment(data: Data) -> SAssignment:
    data = cexpecttyped(data, "data", Data)
    assignee: Expression = _expression(data["assignee"])
    value: Expression = _expression(data["value"])

    return SAssignment(assignee, value)


def _if(data: Data) -> SIf:
    data = cexpecttyped(data, "data", Data)

    branches_raw: list[list[Data | list[Data]]] = cexpecttyped(
        data, "conditional_branches", list[list[Data | list[Data]]]
    )
    conditional_branches: list[tuple[Expression, list[Statement]]] = []

    for branch in branches_raw:
        cond_data: Data = cexpecttyped(branch, 0, Data)  # type: ignore
        body_data_list: list[Data] = cexpecttyped(branch, 1, list[Data])  # type: ignore
        condition: Expression = _expression(cond_data)
        body: list[Statement] = [_statement(stmt) for stmt in body_data_list]
        conditional_branches.append((condition, body))

    else_raw: Optional[list[Data]] = cexpecttyped(
        data, "else_branch", Optional[list[Data]]
    )
    else_branch: Optional[list[Statement]] = None

    if else_raw is not None:
        else_branch = [_statement(stmt) for stmt in else_raw]

    return SIf(conditional_branches, else_branch)


def _while(data: Data) -> SWhile:
    data = cexpecttyped(data, "data", Data)
    condition: Expression = _expression(data["condition"])

    body_raw: list[Data] = cexpecttyped(data, "body", list[Data])
    body: list[Statement] = [_statement(stmt) for stmt in body_raw]

    return SWhile(condition, body)


def _return(data: Data) -> SReturn:
    ret_data: Optional[Data] = cexpecttyped(data, "data", Optional[Data])
    value: Optional[Expression] = None

    if ret_data is not None:
        value = _expression(ret_data)

    return SReturn(value)


def _expression_stmt(data: Data) -> SExpression:
    data = cexpecttyped(data, "data", Data)
    value: Expression = _expression(data)

    return SExpression(value)


def _expression(data: Data) -> Expression:
    data = _unwrap_spanned(data)
    node_type: NodeType = cexpecttyped(data, "type", NodeType)

    match node_type:
        case "Literal":
            return _literal_expr(data)
        case "Identifier":
            return _identifier(data)
        case "Binary":
            return _binary(data)
        case "Unary":
            return _unary(data)
        case "Call":
            return _call(data)
        case "MemberAccess":
            return _member_access(data)
        case "Self_":
            return ESelf_()
        case _:
            unreachable()


def _literal_expr(data: Data) -> ELiteral:
    data = cexpecttyped(data, "data", Data)
    value: Literal = _literal(data)

    return ELiteral(value)


def _literal(data: Data) -> Literal:
    node_type: NodeType = cexpecttyped(data, "type", NodeType)
    value = cexpecttyped(data, "data", int | float | str | bool)

    match node_type:
        case "Integer":
            return Integer(value)  # type: ignore
        case "Float":
            return Float(value)  # type: ignore
        case "String":
            return String(value)  # type: ignore
        case "Boolean":
            return Boolean(value)  # type: ignore
        case _:
            unreachable()


def _identifier(data: Data) -> EIdentifier:
    value: str = cexpecttyped(data, "data", str)

    return EIdentifier(value)


def _binary(data: Data) -> EBinary:
    data = cexpecttyped(data, "data", Data)

    left: Expression = _expression(data["left"])
    op: BinaryOperator = _binary_op(data["operator"])
    right: Expression = _expression(data["right"])

    return EBinary(left, op, right)


def _binary_op(data: Data) -> BinaryOperator:
    return cexpecttyped(data, "type", BinaryOperator)


def _unary(data: Data) -> EUnary:
    data = cexpecttyped(data, "data", Data)

    operator: UnaryOperator = _unary_op(data["operator"])
    operand: Expression = _expression(data["operand"])

    return EUnary(operator, operand)


def _unary_op(data: Data) -> UnaryOperator:
    return cexpecttyped(data, "type", UnaryOperator)


def _call(data: Data) -> ECall:
    data = cexpecttyped(data, "data", Data)
    callee: Expression = _expression(data["callee"])

    args_raw: list[Data] = cexpecttyped(data, "arguments", list[Data])
    arguments: list[Expression] = [_expression(arg) for arg in args_raw]

    return ECall(callee, arguments)


def _member_access(data: Data) -> EMemberAccess:
    data = cexpecttyped(data, "data", Data)
    obj: Expression = _expression(data["object"])
    member: str = cexpecttyped(data, "member", str)

    return EMemberAccess(object=obj, member=member)


__all__ = ["Program", "parse_program"]
