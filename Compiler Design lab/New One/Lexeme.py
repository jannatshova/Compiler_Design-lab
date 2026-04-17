import re
from collections import namedtuple

token_specification = [
    ('KEYWORD', r'\b(int|float|return|if|else|while|for)\b'), 
    ('ID', r'[A-Za-z_]\w*'),                                  
    ('FLOAT', r'\b\d+\.\d+\b|\b\d+\.\b|\b\.\d+\b'),           
    ('NUMBER', r'\b\d+\b'),                                   
    ('ESCAPE', r'\\\\'),                                      
    ('ASSIGN', r'='),                                         
    ('PLUS', r'\+'),                                          
    ('MINUS', r'-'),                                         
    ('MULT', r'\*'),                                         
    ('DIV', r'/'),                                           
    ('LPAREN', r'\('),                                        
    ('RPAREN', r'\)'),                                       
    ('LBRACE', r'\{'),                                        
    ('RBRACE', r'\}'),                                        
    ('COMMA', r','),                                          
    ('SEMICOLON', r';'),                                     
    ('SKIP', r'[ \t]+'),                                     
    ('NEWLINE', r'\n'),                                      
    ('MISMATCH', r'.'),                                       
]

Token = namedtuple('Token', ['type', 'value', 'line', 'column'])

def remove_comments(code):
    code = re.sub(r'//.*', '', code) 
    code = re.sub(r'/\*.*?\*/', '', code, flags=re.DOTALL) 
    return code

def tokenize(code):
    tokens = []
    symbol_table = {}
    current_data_type = None
    line_num, line_start = 1, 0
    token_regex = '|'.join(f'(?P<{pair[0]}>{pair[1]})' for pair in token_specification)

    for match in re.finditer(token_regex, code):
        kind = match.lastgroup
        value = match.group()
        column = match.start() - line_start

        if kind == 'NEWLINE':
            line_start = match.end()
            line_num += 1
        elif kind == 'SKIP':
            continue
        elif kind == 'MISMATCH':
            print(f"Unexpected character {value!r} at line {line_num}, column {column}")
            raise RuntimeError(f"Unexpected character {value!r} at line {line_num}")
        else:
            tokens.append(Token(kind, value, line_num, column))
            if kind == 'KEYWORD' and value in ['int', 'float']:
                current_data_type = value
            if kind == 'ID' and value not in symbol_table:
                symbol_table[value] = {'Token': 'ID', 'Type': current_data_type or 'Unknown', 'Line': line_num}
            if kind in ['SEMICOLON', 'COMMA']:
                current_data_type = None  

    return tokens, symbol_table

def write_output_to_file(tokens, symbol_table, output_file):
    with open(output_file, 'w') as file:
        file.write(f"{'Lexeme':<15}{'Token Name':<15}{'Attribute Value'}\n")
        file.write('-' * 45 + '\n')
        for token in tokens:
            attribute = token.value if token.type in ['NUMBER', 'FLOAT'] else '-'
            if token.type == 'ID':
                attribute = 'pointer to symbol table entry'
            file.write(f"{token.value:<15}{token.type:<15}{attribute}\n")

        file.write("\nSymbol Table:\n")
        file.write(f"{'Symbol':<15}{'Token':<15}{'Type':<10}{'Line'}\n")
        file.write('-' * 50 + '\n')
        for symbol, attributes in symbol_table.items():
            file.write(f"{symbol:<15}{attributes['Token']:<15}{attributes['Type']:<10}{attributes['Line']}\n")

def main():
    input_file = 'input1.txt'  
    output_file = 'output1.txt'  

    with open(input_file, 'r') as file:
        source_code = file.read()
    source_code = remove_comments(source_code)
    tokens, symbol_table = tokenize(source_code)

    write_output_to_file(tokens, symbol_table, output_file)
    print(f"Token and Symbol Table have been written to {output_file}")

if __name__ == '__main__':
    main()
