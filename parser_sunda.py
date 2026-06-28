from ast_nodes import *
from lexer import Token

class Parser:
    def __init__(self, lexer):
        self.lexer = lexer
        self.current_token = self.lexer.get_next_token()

    def error(self, msg="Invalid syntax"):
        raise Exception(f"Parser Error: {msg} at token {self.current_token}")

    def eat(self, token_type):
        if self.current_token.type == token_type:
            self.current_token = self.lexer.get_next_token()
        else:
            self.error(f"Expected {token_type}, got {self.current_token.type}")

    def parse(self):
        return self.program()

    def program(self):
        statements = self.statement_list()
        return Program(statements)

    def statement_list(self):
        statements = []
        while self.current_token.type in ('ANGKA', 'TEKS', 'ID', 'TULIS', 'LAMUN', 'BARI'):
            statements.append(self.statement())
        return statements

    def statement(self):
        if self.current_token.type in ('ANGKA', 'TEKS'):
            return self.var_decl()
        elif self.current_token.type == 'ID':
            return self.assign()
        elif self.current_token.type == 'TULIS':
            return self.print_stmt()
        elif self.current_token.type == 'LAMUN':
            return self.if_stmt()
        elif self.current_token.type == 'BARI':
            return self.while_stmt()
        else:
            self.error()

    def var_decl(self):
        token_type = self.current_token.type
        self.eat(token_type) # 'ANGKA' or 'TEKS'
        var_name = self.current_token.value
        self.eat('ID')
        self.eat('ASSIGN')
        expr = self.expr()
        self.eat('SEMI')
        return VarDecl(var_name, expr)

    def assign(self):
        var_name = self.current_token.value
        self.eat('ID')
        self.eat('ASSIGN')
        expr = self.expr()
        self.eat('SEMI')
        return Assign(var_name, expr)

    def print_stmt(self):
        self.eat('TULIS')
        expr = self.expr()
        self.eat('SEMI')
        return Print(expr)

    def if_stmt(self):
        self.eat('LAMUN')
        self.eat('LPAREN')
        condition = self.expr()
        self.eat('RPAREN')
        block = self.block()
        
        else_block = None
        if self.current_token.type == 'ATAWA':
            self.eat('ATAWA')
            else_block = self.block()
            
        return If(condition, block, else_block)

    def while_stmt(self):
        self.eat('BARI')
        self.eat('LPAREN')
        condition = self.expr()
        self.eat('RPAREN')
        block = self.block()
        return While(condition, block)

    def block(self):
        self.eat('LBRACE')
        statements = self.statement_list()
        self.eat('RBRACE')
        return Block(statements)

    def expr(self):
        node = self.arith_expr()
        
        if self.current_token.type in ('EQ', 'LT', 'GT'):
            op = self.current_token
            self.eat(op.type)
            right = self.arith_expr()
            node = BinOp(left=node, op=op.type, right=right)
            
        return node

    def arith_expr(self):
        node = self.term()
        
        while self.current_token.type in ('PLUS', 'MINUS'):
            token = self.current_token
            self.eat(token.type)
            node = BinOp(left=node, op=token.type, right=self.term())
            
        return node

    def term(self):
        node = self.factor()
        
        while self.current_token.type in ('MUL', 'DIV'):
            token = self.current_token
            self.eat(token.type)
            node = BinOp(left=node, op=token.type, right=self.factor())
            
        return node

    def factor(self):
        token = self.current_token
        if token.type == 'NUM':
            self.eat('NUM')
            return Num(token.value)
        elif token.type == 'STRING':
            self.eat('STRING')
            return StringVal(token.value)
        elif token.type == 'ID':
            self.eat('ID')
            return Var(token.value)
        elif token.type == 'LPAREN':
            self.eat('LPAREN')
            node = self.expr()
            self.eat('RPAREN')
            return node
        else:
            self.error()
