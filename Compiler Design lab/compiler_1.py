import re

c_keywords = {"False", "None", "True",  "int", "async", "break",  "continue", 
    "else", "except", "do","while","for", "from", "global", "if", "import", 
     "not", "or", "pass","return", "try"}

symbols_name= {  '!': "Exclamation Mark",'@': "At the rate", '<': "Less than", '>': "Greater than",
               '=': "Equal to", '&': "And operator", '.':"Dot", ',' : "Comma", '%': "Percentage", '#':"Hashtag",'(': "first bracket", ')': "Closing of fist bracket"
              ,';':"Semicolon" }

data_types =("int", "float", "string","double","char")

def remove_comments(code):

    code = re.sub(r'//.*', '', code)
    code = re.sub(r'/\*.*?\*/', '', code, flags=re.DOTALL)
   
    return code

def list_keywords(code,output_file):
  
    words = re.findall(r'\b[a-zA-Z_][a-zA-Z0-9_]*\b', code)

    found_keywords = set()

    for word in words:
        if word in c_keywords:
            found_keywords.add(word)

    output_file.write("\nKeywords found in the code:\n")
    for keyword in found_keywords:
        output_file.write(f"{keyword}\n")       
  
def detect_special_symbols(code,output_file):

    special_symbols = re.findall(r'[!@<>?=&#.,;()%]',code)
    output_file.write("\nSpecial symbols found in the code:\n")
    output_file.write(f"{'Symbol':<10} {'Name':<25}\n")
    output_file.write(f"{'-' * 10} {'-' * 25}\n")

    for symbol in special_symbols:
        symbol_name = symbols_name.get(symbol, "Unknown Symbol")
        output_file.write(f" {symbol:<10} {symbol_name:<25}\n")

def detect_variables_and_numbers(code, output_file):

    pattern = r'\b(' + '|'.join(data_types) + r')\b\s+([a-zA-Z_][a-zA-Z0-9_]*)'
    matches = re.findall(pattern, code)

    int_pattern = r'\b\d+\b'  
    float_pattern = r'\b\d+\.\d+\b' 
    floats = re.findall(float_pattern, code)
    ints = re.findall(int_pattern, code)

    ints = [i for i in ints if i not in floats]

    output_file.write("\nVariables and their types found in the code:\n")
    output_file.write(f"{'Variable Name':<20} {'Variable Type':<15}\n")
    output_file.write(f"{'-' * 20} {'-' * 15}\n")

    for var_type, var_name in matches:
        output_file.write(f"{var_name:<20} {var_type:<15}\n")


    output_file.write("\n Numbers found in the code:\n")
    output_file.write(f"{'Number':<15}\n")
    output_file.write(f"{'-' * 15}\n")
 
    for number in floats:
        output_file.write(f"{number:<15} {'float':<10}\n")
    
   
    for number in ints:
        output_file.write(f"{number:<15} {'int':<10}\n")      

 
def main():
    input_filename = r'C:\3-2 term\Compiler Design\Compiler Design lab\inputfile.txt'
    output_filename = r'C:\3-2 term\Compiler Design\Compiler Design lab\outputfile.txt'

    try:
        with open(input_filename, 'r') as input_file:
            code = input_file.read()
    except FileNotFoundError:
        print(f"Error: {input_filename} not found!")
        return
    
    cleaned_code = remove_comments(code)

    with open(output_filename, 'w') as output_file:
        output_file.write(cleaned_code)
        list_keywords(cleaned_code,output_file)
        detect_special_symbols(cleaned_code,output_file)
        detect_variables_and_numbers(cleaned_code, output_file)
        

if __name__ == "__main__":
    main()
