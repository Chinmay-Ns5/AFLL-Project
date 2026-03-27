# parser.py — Updated combined parser for HTML + CSS constructs
import ply.yacc as yacc
from lexer import tokens

# Start rule
start = 'statement'

# ---------------------------------------
# HTML ELEMENTS
# ---------------------------------------

def p_html_element(p):
    '''
    html_element : LT NAME GT content LT SLASH NAME GT
                 | LT NAME attribute_list GT content LT SLASH NAME GT
    '''
    start = p[2]
    end = p[len(p)-2]

    if start != end:
        print(f"❌ Tag mismatch: <{start}>...</{end}>")
    else:
        print(f"✅ Valid HTML element: <{start}>...</{end}>")

def p_html_empty_element(p):
    '''
    html_empty_element : LT NAME GT LT SLASH NAME GT
                       | LT NAME attribute_list GT LT SLASH NAME GT
    '''
    start = p[2]
    end = p[len(p)-2]

    if start != end:
        print(f"❌ Tag mismatch: <{start}></{end}>")
    else:
        print(f"✅ Valid empty HTML element: <{start}></{end}>")

# ---------------------------------------
# SELF-CLOSING TAGS
# ---------------------------------------

def p_self_closing_tag(p):
    '''
    self_closing_tag : LT NAME SLASH GT
                     | LT NAME attribute_list SLASH GT
    '''
    print("✅ Valid self-closing HTML tag")

# ---------------------------------------
# HTML OPENING TAGS ONLY
# ---------------------------------------

def p_html_open_tag(p):
    '''
    html_open_tag : LT NAME GT
                  | LT NAME attribute_list GT
    '''
    print("✅ Valid HTML opening tag")

# ---------------------------------------
# ATTRIBUTES
# ---------------------------------------

def p_attribute_list(p):
    '''
    attribute_list : attribute_list attribute
                   | attribute
    '''
    pass

def p_attribute(p):
    '''
    attribute : NAME EQUALS STRING
    '''
    pass

# ---------------------------------------
# CONTENT inside tags
# ---------------------------------------

def p_content(p):
    '''
    content : content item
            | item
            |
    '''
    pass

def p_item(p):
    '''
    item : TEXT
         | html_element
         | html_empty_element
         | self_closing_tag
    '''
    pass

# ---------------------------------------
# CSS: property + rules
# ---------------------------------------

def p_css_property(p):
    '''
    css_property : NAME COLON STRING SEMICOLON
    '''
    print("✅ Valid CSS property")

def p_css_rule(p):
    '''
    css_rule : NAME LBRACE css_properties RBRACE
    '''
    print("✅ Valid CSS rule block")

def p_css_properties(p):
    '''
    css_properties : css_properties css_property
                   | css_property
                   |
    '''
    pass

# ---------------------------------------
# TOP-LEVEL STATEMENT
# ---------------------------------------

def p_statement(p):
    '''
    statement : html_element
              | html_empty_element
              | self_closing_tag
              | html_open_tag
              | css_property
              | css_rule
    '''
    pass

# ---------------------------------------
# ERROR HANDLER
# ---------------------------------------

def p_error(p):
    if p:
        print(f"❌ Invalid syntax near token: {p.type} ('{p.value}')")
    else:
        print("❌ Invalid syntax: Unexpected end of input")

# Build parser
parser = yacc.yacc(debug=False, write_tables=False)
