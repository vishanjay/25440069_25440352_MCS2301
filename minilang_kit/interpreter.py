"""MiniLang evaluation with static or dynamic scoping (Task 4)."""
from dataclasses import dataclass

from .ast_nodes import BinOp, Bool, Call, FunDef, If, Let, Max, Node, Not, Num, Var
from .errors import RuntimeErrorML


@dataclass
class Closure:
    param: str
    body: Node
    defining_env: dict


# Dynamic scoping can replace a statically checked binding with a different
# type. Python treats bool as a subclass of int, so use exact type checks.
def integer(value) -> int:
    if type(value) is not int:
        raise RuntimeErrorML("expected an integer")
    return value


def boolean(value) -> bool:
    if type(value) is not bool:
        raise RuntimeErrorML("expected a boolean")
    return value


def divide(a: int, b: int) -> int:
    if b == 0:
        raise RuntimeErrorML("division by zero")
    # Divide magnitudes first so the result truncates toward zero.
    quotient = abs(a) // abs(b)
    return -quotient if (a < 0) != (b < 0) else quotient


def evaluate_binary(node: BinOp, env: dict, scope: str):
    op = node.op
    left = evaluate(node.left, env, scope)

    # Short-circuit: only evaluate the right operand if it can affect the result.
    if op == "and":
        return boolean(left) and boolean(evaluate(node.right, env, scope))
    if op == "or":
        return boolean(left) or boolean(evaluate(node.right, env, scope))

    right = evaluate(node.right, env, scope)
    if op == "!=":
        if type(left) is not type(right):
            raise RuntimeErrorML("!= requires matching types")
        return left != right

    a, b = integer(left), integer(right)
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        return divide(a, b)
    if op == "^":
        if b < 0:
            raise RuntimeErrorML("negative exponent")
        return a ** b
    if op == "<":
        return a < b
    if op == "<=":
        return a <= b
    if op == "==":
        return a == b
    raise RuntimeErrorML(f"unknown operator '{op}'")


def evaluate(node: Node, env: dict, scope: str) -> int | bool:
    """Evaluate a type-checked expression without mutating its environment."""
    if isinstance(node, (Num, Bool)):
        return node.value

    if isinstance(node, Var):
        if node.name not in env:
            raise RuntimeErrorML(f"unbound variable '{node.name}'")
        value = env[node.name]
        if isinstance(value, Closure):
            raise RuntimeErrorML(f"function '{node.name}' requires an argument")
        return value

    if isinstance(node, BinOp):
        return evaluate_binary(node, env, scope)

    if isinstance(node, Not):
        return not boolean(evaluate(node.expr, env, scope))

    if isinstance(node, Max):
        left = integer(evaluate(node.left, env, scope))
        right = integer(evaluate(node.right, env, scope))
        return max(left, right)

    if isinstance(node, Let):
        value = evaluate(node.value, env, scope)
        return evaluate(node.body, env | {node.name: value}, scope)

    if isinstance(node, If):
        condition = boolean(evaluate(node.cond, env, scope))
        branch = node.then_branch if condition else node.else_branch
        return evaluate(branch, env, scope)

    if isinstance(node, FunDef):
        # Every binding creates a fresh dictionary, so this one stays intact.
        function = Closure(node.param, node.body, env)
        return evaluate(node.rest, env | {node.name: function}, scope)

    if isinstance(node, Call):
        function = env.get(node.name)
        if not isinstance(function, Closure):
            raise RuntimeErrorML(f"'{node.name}' is not a function")

        # Both modes evaluate the argument at the call site. Only the
        # environment used for free names in the body depends on scope.
        argument = integer(evaluate(node.arg, env, scope))
        base = function.defining_env if scope == "static" else env
        body_env = base | {function.param: argument}
        try:
            return integer(evaluate(function.body, body_env, scope))
        except RecursionError:
            raise RuntimeErrorML("function call depth exceeded") from None

    raise RuntimeErrorML(f"unsupported expression: {type(node).__name__}")


def format_value(value) -> str:
    """Print values as required: 7, true or false."""
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)
