import sys
from lexer import Lexer
from parser_sunda import Parser
from semantic import SemanticAnalyzer
from optimization import Optimizer
from codegen import CodeGenerator

def compile_sunda(filename):
    print(f"--- Membaca file: {filename} ---")
    with open(filename, 'r') as f:
        source_code = f.read()

    print("\n[1] LEXER: Melakukan Tokenisasi...")
    lexer = Lexer(source_code)
    # Print tokens for demonstration
    temp_lexer = Lexer(source_code)
    tokens = []
    while True:
        tok = temp_lexer.get_next_token()
        tokens.append(tok)
        if tok.type == 'EOF':
            break
    print(f"Tokens: {[t.type for t in tokens]}")

    print("\n[2] PARSER: Membangun AST...")
    parser = Parser(lexer)
    ast = parser.parse()
    print("AST berhasil dibangun.")

    print("\n[3] SEMANTIC: Pengecekan Variabel...")
    semantic_analyzer = SemanticAnalyzer()
    semantic_analyzer.analyze(ast)
    print("Pengecekan semantik berhasil (tidak ada error).")

    print("\n[4] OPTIMIZATION: Constant Folding...")
    optimizer = Optimizer()
    optimized_ast = optimizer.optimize(ast)
    print("Optimasi berhasil dilakukan.")

    print("\n[5] CODE GENERATOR: Menghasilkan kode Python...")
    codegen = CodeGenerator()
    target_code = codegen.generate(optimized_ast)
    
    print("\n=== HASIL KODE PYTHON ===")
    print(target_code)
    print("=========================\n")

    print("[6] EKSEKUSI PROGRAM:")
    exec(target_code)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Penggunaan: python main.py <file.sunda>")
        sys.exit(1)
    
    compile_sunda(sys.argv[1])
