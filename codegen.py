from ast_nodes import *

class CodeGenerator:
    def __init__(self):
        self.code = []
        self.indent_level = 0

    def add_line(self, line):
        indent = "    " * self.indent_level
        self.code.append(indent + line)

    def generate(self, node):
        method_name = f'visit_{type(node).__name__}'
        visitor = getattr(self, method_name, self.generic_visit)
        return visitor(node)

    def generic_visit(self, node):
        raise Exception(f"No visit_{type(node).__name__} method")

    def visit_Program(self, node):
        for stmt in node.statements:
            self.generate(stmt)
        return "\n".join(self.code)

    def visit_VarDecl(self, node):
        expr_code = self.generate(node.expr)
        self.add_line(f"{node.var_name} = {expr_code}")

    def visit_Assign(self, node):
        expr_code = self.generate(node.expr)
        self.add_line(f"{node.var_name} = {expr_code}")

    def visit_Print(self, node):
        expr_code = self.generate(node.expr)
        self.add_line(f"print({expr_code})")
        
    def visit_If(self, node):
        cond_code = self.generate(node.condition)
        self.add_line(f"if {cond_code}:")
        self.generate(node.block)
        if node.else_block:
            self.add_line("else:")
            self.generate(node.else_block)
        
    def visit_While(self, node):
        cond_code = self.generate(node.condition)
        self.add_line(f"while {cond_code}:")
        self.generate(node.block)
        
    def visit_Block(self, node):
        self.indent_level += 1
        if not node.statements:
            self.add_line("pass")
        else:
            for stmt in node.statements:
                self.generate(stmt)
        self.indent_level -= 1

    def visit_BinOp(self, node):
        left_code = self.generate(node.left)
        right_code = self.generate(node.right)
        op_map = {
            'PLUS': '+',
            'MINUS': '-',
            'MUL': '*',
            'DIV': '//',
            'EQ': '==',
            'LT': '<',
            'GT': '>'
        }
        return f"({left_code} {op_map[node.op]} {right_code})"

    def visit_Num(self, node):
        return str(node.value)

    def visit_StringVal(self, node):
        return f'"{node.value}"'

    def visit_Var(self, node):
        return node.var_name
