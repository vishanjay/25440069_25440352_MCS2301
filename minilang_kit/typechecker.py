"""Static type checking for MiniLang (Task 3).

The inherited attribute env maps names to types. Each call to type_of
returns the synthesised type of its expression, or raises TypeCheckError.
"""
from .ast_nodes import BinOp, Bool, Call, FunDef, If, Let, Max, Node, Not, Num, Var
from .errors import TypeCheckError

INT, BOOL, FUN = "int", "bool", "int -> int"


def require(actual: str, expected: str, context: str) -> None:
    if actual != expected:
        raise TypeCheckError(f"{context} requires {expected}, got {actual}")


def type_of(node: Node, env: dict[str, str]) -> str:
    if isinstance(node, Num):
        return INT
    if isinstance(node, Bool):
        return BOOL

    if isinstance(node, Var):
        if node.name not in env:
            raise TypeCheckError(f"undeclared variable '{node.name}'")
        if env[node.name] == FUN:
            raise TypeCheckError(f"function '{node.name}' requires an argument")
        return env[node.name]

    if isinstance(node, Not):
        require(type_of(node.expr, env), BOOL, "not")
        return BOOL

    if isinstance(node, Max):
        require(type_of(node.left, env), INT, "first argument of max")
        require(type_of(node.right, env), INT, "second argument of max")
        return INT

    if isinstance(node, BinOp):
        left = type_of(node.left, env)
        right = type_of(node.right, env)
        op = node.op

        # Only != accepts a pair of booleans as well as a pair of integers.
        if op == "!=":
            if left != right:
                raise TypeCheckError(f"!= requires matching types, got {left} and {right}")
            return BOOL

        if op in ("and", "or"):
            operand, result = BOOL, BOOL
        elif op in ("<", "==", "<="):
            operand, result = INT, BOOL
        elif op in ("+", "-", "*", "/", "^"):
            operand, result = INT, INT
        else:
            raise TypeCheckError(f"unknown operator '{op}'")

        require(left, operand, f"left operand of '{op}'")
        require(right, operand, f"right operand of '{op}'")
        return result

    if isinstance(node, If):
        require(type_of(node.cond, env), BOOL, "if condition")
        then_type = type_of(node.then_branch, env)
        else_type = type_of(node.else_branch, env)
        if then_type != else_type:
            raise TypeCheckError(
                f"if branches must have the same type, got {then_type} and {else_type}"
            )
        return then_type

    if isinstance(node, Let):
        # The binding is visible only in the body, even when it shadows a name.
        value_type = type_of(node.value, env)
        return type_of(node.body, env | {node.name: value_type})

    if isinstance(node, FunDef):
        # A non-recursive function sees its parameter but not its new name.
        body_type = type_of(node.body, env | {node.param: INT})
        require(body_type, INT, f"body of function '{node.name}'")
        return type_of(node.rest, env | {node.name: FUN})

    if isinstance(node, Call):
        if node.name not in env:
            raise TypeCheckError(f"undeclared function '{node.name}'")
        if env[node.name] != FUN:
            raise TypeCheckError(f"'{node.name}' is not a function")
        require(type_of(node.arg, env), INT, f"argument of '{node.name}'")
        return INT

    raise TypeCheckError(f"unsupported expression: {type(node).__name__}")


def check(node: Node) -> str:
    return type_of(node, {})
