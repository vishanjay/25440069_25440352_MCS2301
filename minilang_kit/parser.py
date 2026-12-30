"""Recursive-descent parser for MiniLang (Task 2)

The helper methods below handle the token stream and produce parse errors
in the required format. Write one parse_... method per nonterminal of your
grammar (grammar.ebnf), and rewrite left-recursive rules as loops
(left-associative) or right recursion (right-associative).
"""
from .ast_nodes import BinOp, Bool, Call, FunDef, If, Let, Max, Node, Not, Num, Var
from .errors import ParseError
from .lexer import Token, tokenize


class Parser:
    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.pos = 0

    # ---- helpers ----

    def peek(self) -> Token:
        return self.tokens[self.pos]

    def advance(self) -> Token:
        tok = self.tokens[self.pos]
        if tok.kind != "EOF":
            self.pos += 1
        return tok

    def check(self, kind: str, value: str | None = None) -> bool:
        tok = self.peek()
        return tok.kind == kind and (value is None or tok.value == value)

    def match(self, kind: str, value: str | None = None) -> bool:
        """Consume the next token if it matches; return whether it did."""
        if self.check(kind, value):
            self.advance()
            return True
        return False

    def expect(self, kind: str, value: str | None = None) -> Token:
        """Consume the next token, or raise a parse error at its position."""
        if self.check(kind, value):
            return self.advance()
        tok = self.peek()
        wanted = value if value is not None else kind.lower()
        raise ParseError(tok.line, tok.col, wanted)

    # ---- grammar ----

    def parse_program(self) -> Node:
        node = self.parse_expr()
        self.expect("EOF")          # the whole input must be one expression
        return node

    def parse_expr(self) -> Node:
        if self.match("KEYWORD", "let"):
            return self.parse_let()
        if self.match("KEYWORD", "if"):
            cond = self.parse_expr()
            self.expect("KEYWORD", "then")
            then_branch = self.parse_expr()
            self.expect("KEYWORD", "else")
            else_branch = self.parse_expr()
            return If(cond, then_branch, else_branch)
        return self.parse_or()

    def parse_let(self) -> Node:
        # Both binding forms start with 'let', already consumed by parse_expr.
        if self.match("KEYWORD", "fun"):
            name = self.expect("IDENT").value
            self.expect("OP", "(")
            param = self.expect("IDENT").value
            self.expect("OP", ")")
            self.expect("OP", "=")
            body = self.parse_expr()
            self.expect("KEYWORD", "in")
            return FunDef(name, param, body, self.parse_expr())

        name = self.expect("IDENT").value
        self.expect("OP", "=")
        value = self.parse_expr()
        self.expect("KEYWORD", "in")
        return Let(name, value, self.parse_expr())

    # At each left-associative level, the next tighter level parses operands.
    # A loop replaces left recursion and keeps the tree built so far on the left.
    def parse_or(self) -> Node:
        left = self.parse_and()
        while self.match("KEYWORD", "or"):
            left = BinOp("or", left, self.parse_and())
        return left

    def parse_and(self) -> Node:
        left = self.parse_not()
        while self.match("KEYWORD", "and"):
            left = BinOp("and", left, self.parse_not())
        return left

    def parse_not(self) -> Node:
        if self.match("KEYWORD", "not"):
            return Not(self.parse_not())
        return self.parse_comparison()

    def parse_comparison(self) -> Node:
        left = self.parse_sum()
        operators = ("<", "==", "<=", "!=")
        if self.peek().value in operators:
            op = self.advance().value
            right = self.parse_sum()
            # The optional comparison in the grammar cannot repeat.
            tok = self.peek()
            if tok.value in operators:
                raise ParseError(tok.line, tok.col, "end of comparison")
            return BinOp(op, left, right)
        return left

    def parse_sum(self) -> Node:
        left = self.parse_product()
        while self.peek().value in ("+", "-"):
            op = self.advance().value
            left = BinOp(op, left, self.parse_product())
        return left

    def parse_product(self) -> Node:
        left = self.parse_power()
        while self.peek().value in ("*", "/"):
            op = self.advance().value
            left = BinOp(op, left, self.parse_power())
        return left

    def parse_power(self) -> Node:
        # d1 = 9: a ^ b ^ c groups as (a ^ b) ^ c.
        left = self.parse_atom()
        while self.match("OP", "^"):
            left = BinOp("^", left, self.parse_atom())
        return left

    def parse_atom(self) -> Node:
        if self.check("INT"):
            return Num(int(self.advance().value))
        if self.match("KEYWORD", "true"):
            return Bool(True)
        if self.match("KEYWORD", "false"):
            return Bool(False)
        if self.match("OP", "("):
            expr = self.parse_expr()
            self.expect("OP", ")")
            return expr
        if self.match("KEYWORD", "max"):
            self.expect("OP", "(")
            left = self.parse_expr()
            self.expect("OP", ",")
            right = self.parse_expr()
            self.expect("OP", ")")
            return Max(left, right)
        if self.check("IDENT"):
            name = self.advance().value
            if self.match("OP", "("):
                arg = self.parse_expr()
                self.expect("OP", ")")
                return Call(name, arg)
            return Var(name)

        tok = self.peek()
        raise ParseError(tok.line, tok.col, "an expression")


def parse(source: str) -> Node:
    return Parser(tokenize(source)).parse_program()
