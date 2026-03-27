# HTML + CSS Syntax Validator

This project is a small syntax validator for simplified HTML and CSS snippets, built in Python using PLY (Python Lex-Yacc).

It was developed as part of an AFLL assignment and checks whether an input snippet matches the grammar implemented in the lexer and parser.

## Features

- Validates basic HTML opening, closing, empty, and self-closing tags
- Supports HTML attributes such as `class="box"` or `src="image.jpg"`
- Supports nested HTML content
- Validates simple CSS properties
- Validates simple CSS rule blocks
- Provides clear success and error messages for valid and invalid input

## Project Structure

- [main.py](C:/Users/chinm/Desktop/sem%203/afll%20project/FINAL_SUBMISSION/main.py)  
  Runs the interactive validator and accepts user input

- [lexer.py](C:/Users/chinm/Desktop/sem%203/afll%20project/FINAL_SUBMISSION/lexer.py)  
  Defines lexical rules for tokenizing HTML/CSS-style input

- [parser.py](C:/Users/chinm/Desktop/sem%203/afll%20project/FINAL_SUBMISSION/parser.py)  
  Defines grammar rules and validation messages

## Requirements

- Python 3.x
- `ply`

Install the dependency with:

```bash
pip install ply
```

## How to Run

From the project folder, run:

```bash
python main.py
```

You will see an interactive prompt where you can enter HTML or CSS snippets one by one.

Type:

```text
exit
```

to close the program.

## Supported Input Forms

### HTML

- Full element

```html
<p>Hello</p>
```

- Nested elements

```html
<div><p>Hello</p></div>
```

- Element with attributes

```html
<img src="a.jpg"></img>
```

- Empty element with separate closing tag

```html
<br></br>
```

- Self-closing tag

```html
<img src="a.jpg"/>
```

- Opening tag only

```html
<p>
```

### CSS

- Single property

```css
color:"red";
```

- Rule block

```css
p { color:"red"; font_size:"20px"; }
```

## Example Session

```text
=== HTML + CSS Syntax Validator===
Enter HTML/CSS snippet: <div><p>Hello</p></div>
Valid HTML element: <div>...</div>

Enter HTML/CSS snippet: color:"red";
Valid CSS property

Enter HTML/CSS snippet: <div><p>Hello</div>
Tag mismatch: <p>...</div>
```

## How It Works

### Lexer

The lexer:

- switches between normal text mode and tag mode
- identifies tokens such as `<`, `>`, `/`, names, strings, and text
- ignores whitespace inside tags

### Parser

The parser:

- checks HTML tag structure
- validates attributes
- supports nested content
- validates CSS property and rule syntax
- reports syntax errors and tag mismatches

## Notes and Limitations

- This is a simplified validator, not a full HTML/CSS parser
- CSS values are currently expected in quoted form such as `"red"` or `"20px"`
- HTML text is handled in a simple way and is intended for assignment-level validation
- Some console output symbols may depend on terminal encoding

## Possible Improvements

- Support more HTML tags and attribute formats
- Support unquoted or more flexible CSS values
- Add line-based or file-based input
- Improve error reporting with line and token position details
- Add automated test cases

## Author

Prepared for the AFLL project submission.
