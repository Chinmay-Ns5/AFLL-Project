# lexer.py – Lexer with states so text between tags is tokenized as TEXT
import ply.lex as lex

# All token names used by parser
tokens = (
    'LT', 'GT', 'SLASH', 'EQUALS',
    'NAME', 'STRING', 'TEXT',
    'LBRACE', 'RBRACE', 'COLON', 'SEMICOLON'
)

# Define lexer states. TAG is exclusive: rules prefixed with t_TAG_ apply only inside tags.
states = (
    ('TAG', 'exclusive'),
)

# -------------------------
# Rules active in the INITIAL state (outside of tags)
# -------------------------

# TEXT: any characters up to (but not including) the next '<'
def t_TEXT(t):
    r'[^<]+'
    # Trim surrounding whitespace. If the result is empty string, skip token.
    stripped = t.value.strip()
    if stripped == "":
        return None
    t.value = stripped
    return t

# When we hit a '<' in INITIAL, emit LT and switch to TAG state
def t_LT(t):
    r'<'
    t.type = 'LT'
    # enter TAG state to parse tag name, attributes, etc.
    t.lexer.begin('TAG')
    return t

# Allow normal whitespace outside tags to be ignored (so blank inputs don't produce tokens)
t_ignore = ''  # don't ignore globally; TEXT handles spaces outside tags

def t_error(t):
    # Unexpected character outside tags
    print(f"Illegal character outside tag: {t.value[0]!r}")
    t.lexer.skip(1)

# -------------------------
# Rules active inside TAG state (between '<' and '>')
# -------------------------

# NAME: tag names and attribute names, only inside TAG state
def t_TAG_NAME(t):
    r'[a-zA-Z_][a-zA-Z0-9_-]*'
    t.type = 'NAME'
    return t

# Slash token inside tags (for closing tags or self-closing)
def t_TAG_SLASH(t):
    r'/'
    t.type = 'SLASH'
    return t

# Equals sign inside tags for attributes
def t_TAG_EQUALS(t):
    r'='
    t.type = 'EQUALS'
    return t

# Quoted string inside tags (attribute values)
def t_TAG_STRING(t):
    r'\"[^\"]*\"'
    t.type = 'STRING'
    return t

# '>' closes the tag: emit GT and switch back to INITIAL
def t_TAG_GT(t):
    r'>'
    t.type = 'GT'
    t.lexer.begin('INITIAL')
    return t

# Also support CSS braces, colon, semicolon inside TAG state if you ever want inline style tokens.
def t_TAG_LBRACE(t):
    r'\{'
    t.type = 'LBRACE'
    return t

def t_TAG_RBRACE(t):
    r'\}'
    t.type = 'RBRACE'
    return t

def t_TAG_COLON(t):
    r':'
    t.type = 'COLON'
    return t

def t_TAG_SEMICOLON(t):
    r';'
    t.type = 'SEMICOLON'
    return t

# Ignore whitespace inside tags (between attributes)
t_TAG_ignore = ' \t\r\n'

def t_TAG_error(t):
    # Unexpected character inside tag
    print(f"Illegal character inside tag: {t.value[0]!r}")
    t.lexer.skip(1)

# Build the lexer
lexer = lex.lex()
