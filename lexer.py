import re

class Token:
    def __init__(self, type, value):
        self.type = type
        self.value = value
    
    def __repr__(self):
        return f"Token({self.type}, {self.value})"

class Lexer:
    def __init__(self, text):
        self.text = text
        self.pos = 0
        self.current_char = self.text[self.pos] if self.text else None

    def advance(self):
        self.pos += 1
        self.current_char = self.text[self.pos] if self.pos < len(self.text) else None

    def skip_whitespace(self):
        while self.current_char is not None and self.current_char.isspace():
            self.advance()
            
    def skip_comment(self):
        while self.current_char is not None and self.current_char != '\n':
            self.advance()
        self.advance()

    def number(self):
        result = ''
        while self.current_char is not None and self.current_char.isdigit():
            result += self.current_char
            self.advance()
        return Token('NUM', int(result))

    def string(self):
        result = ''
        self.advance() # Skip opening quote
        while self.current_char is not None and self.current_char != '"':
            result += self.current_char
            self.advance()
        self.advance() # Skip closing quote
        return Token('STRING', result)

    def identifier(self):
        result = ''
        while self.current_char is not None and (self.current_char.isalnum() or self.current_char == '_'):
            result += self.current_char
            self.advance()
            
        if result == 'angka':
            return Token('ANGKA', result)
        elif result == 'teks':
            return Token('TEKS', result)
        elif result == 'tulis':
            return Token('TULIS', result)
        elif result == 'lamun':
            return Token('LAMUN', result)
        elif result == 'atawa':
            return Token('ATAWA', result)
        elif result == 'bari':
            return Token('BARI', result)
        
        return Token('ID', result)

    def get_next_token(self):
        while self.current_char is not None:
            if self.current_char.isspace():
                self.skip_whitespace()
                continue
                
            if self.current_char == '/' and self.pos + 1 < len(self.text) and self.text[self.pos+1] == '/':
                self.skip_comment()
                continue

            if self.current_char.isdigit():
                return self.number()

            if self.current_char == '"':
                return self.string()

            if self.current_char.isalpha():
                return self.identifier()

            if self.current_char == '=':
                self.advance()
                if self.current_char == '=':
                    self.advance()
                    return Token('EQ', '==')
                return Token('ASSIGN', '=')
                
            if self.current_char == '+':
                self.advance()
                return Token('PLUS', '+')

            if self.current_char == '-':
                self.advance()
                return Token('MINUS', '-')

            if self.current_char == '*':
                self.advance()
                return Token('MUL', '*')

            if self.current_char == '/':
                self.advance()
                return Token('DIV', '/')
                
            if self.current_char == '<':
                self.advance()
                return Token('LT', '<')
                
            if self.current_char == '>':
                self.advance()
                return Token('GT', '>')

            if self.current_char == ';':
                self.advance()
                return Token('SEMI', ';')
                
            if self.current_char == '(':
                self.advance()
                return Token('LPAREN', '(')
                
            if self.current_char == ')':
                self.advance()
                return Token('RPAREN', ')')
                
            if self.current_char == '{':
                self.advance()
                return Token('LBRACE', '{')
                
            if self.current_char == '}':
                self.advance()
                return Token('RBRACE', '}')

            raise Exception(f"Invalid character: {self.current_char}")

        return Token('EOF', None)
