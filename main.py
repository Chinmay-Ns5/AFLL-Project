# main.py — Runner for combined AFLL assignment
from parser import parser
from lexer import lexer

print("=== HTML + CSS Syntax Validator===")
print("Supported constructs:")
print("  - HTML full element: <p></p>")
print("  - Nested HTML elements: <div><p>Hello</p></div>")
print("  - HTML tag with attributes: <img src=\"a.jpg\"> or <p class=\"x\">")
print("  - CSS property: color:\"red\";")
print("  - CSS rule block: p { color:\"red\"; font_size:\"20px\"; }")
print("Type 'exit' to quit.\n")

while True:
    try:
        data = input("Enter HTML/CSS snippet: ").strip()
    except EOFError:
        break
    if not data:
        continue
    if data.lower() == 'exit':
        break
    # Ensure parser uses this lexer instance
    parser.parse(data, lexer=lexer)

