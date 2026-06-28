from ast_nodes import *

class Optimizer:
    def optimize(self, node):
        method_name = f'visit_{type(node).__name__}'
        visitor = getattr(self, method_name, self.generic_visit)
        return visitor(node)

    def generic_visit(self, node):
        return node

    def visit_Program(self, node):
        node.statements = [self.optimize(stmt) for stmt in node.statements]
        return node

    def visit_VarDecl(self, node):
        node.expr = self.optimize(node.expr)
        return node

    def visit_Assign(self, node):
        node.expr = self.optimize(node.expr)
        return node

    def visit_Print(self, node):
        node.expr = self.optimize(node.expr)
        return node
        
    def visit_If(self, node):
        node.condition = self.optimize(node.condition)
        node.block = self.optimize(node.block)
        if node.else_block:
            node.else_block = self.optimize(node.else_block)
        return node
        
    def visit_While(self, node):
        node.condition = self.optimize(node.condition)
        node.block = self.optimize(node.block)
        return node
        
    def visit_Block(self, node):
        node.statements = [self.optimize(stmt) for stmt in node.statements]
        return node

    def visit_BinOp(self, node):
        node.left = self.optimize(node.left)
        node.right = self.optimize(node.right)

        if isinstance(node.left, Num) and isinstance(node.right, Num):
            if node.op == 'PLUS':
                return Num(node.left.value + node.right.value)
            elif node.op == 'MINUS':
                return Num(node.left.value - node.right.value)
            elif node.op == 'MUL':
                return Num(node.left.value * node.right.value)
            elif node.op == 'DIV':
                # Integer division
                return Num(node.left.value // node.right.value)
        return node

    def visit_Num(self, node):
        return node

    def visit_StringVal(self, node):
        return node

    def visit_Var(self, node):
        return node
