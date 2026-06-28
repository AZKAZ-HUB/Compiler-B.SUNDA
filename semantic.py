from ast_nodes import *

class SemanticAnalyzer:
    def __init__(self):
        self.symbol_table = set()

    def analyze(self, node):
        method_name = f'visit_{type(node).__name__}'
        visitor = getattr(self, method_name, self.generic_visit)
        visitor(node)

    def generic_visit(self, node):
        raise Exception(f"No visit_{type(node).__name__} method")

    def visit_Program(self, node):
        for stmt in node.statements:
            self.analyze(stmt)

    def visit_VarDecl(self, node):
        if node.var_name in self.symbol_table:
            raise Exception(f"Semantic Error: Variabel '{node.var_name}' geus aya (sudah dideklarasikan).")
        self.analyze(node.expr)
        self.symbol_table.add(node.var_name)

    def visit_Assign(self, node):
        if node.var_name not in self.symbol_table:
            raise Exception(f"Semantic Error: Variabel '{node.var_name}' can aya (belum dideklarasikan).")
        self.analyze(node.expr)

    def visit_Print(self, node):
        self.analyze(node.expr)
        
    def visit_If(self, node):
        self.analyze(node.condition)
        self.analyze(node.block)
        if node.else_block:
            self.analyze(node.else_block)
        
    def visit_While(self, node):
        self.analyze(node.condition)
        self.analyze(node.block)
        
    def visit_Block(self, node):
        for stmt in node.statements:
            self.analyze(stmt)

    def visit_BinOp(self, node):
        self.analyze(node.left)
        self.analyze(node.right)

    def visit_Num(self, node):
        pass

    def visit_StringVal(self, node):
        pass

    def visit_Var(self, node):
        if node.var_name not in self.symbol_table:
            raise Exception(f"Semantic Error: Variabel '{node.var_name}' can aya (belum dideklarasikan).")
