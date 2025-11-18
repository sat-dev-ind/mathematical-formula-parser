# Mathematical Formula Parser

A Python service that parses and evaluates mathematical formulas using the **Shunting Yard Algorithm** and strict Test-Driven Development (TDD) methodology.

## Project Status

**Current Version**: 1.0.0  
**Last Updated**: November 18, 2025  
**Implementation Status**: 89% Complete (25/28 requirements)

### Implemented Features

#### ✅ FR-1: Basic Arithmetic Operations (COMPLETE)

**FR-1.1: Addition**
- Basic addition: `parse("2 + 3")` → `5`
- Floating-point: `parse("1.5 + 2.5")` → `4.0`
- Negative numbers: `parse("-5 + 3")` → `-2`
- Multiple operations: `parse("1 + 2 + 3")` → `6`

**FR-1.2: Subtraction**
- Basic subtraction: `parse("10 - 4")` → `6`
- Negative results: `parse("5 - 8")` → `-3`
- Multiple operations: `parse("10 - 3 - 2")` → `5`
- Double negatives: `parse("5 - -3")` → `8`

**FR-1.3: Multiplication** ⭐ NEW
- Basic multiplication: `parse("5 * 6")` → `30`
- Floating-point: `parse("2.5 * 4")` → `10.0`
- Multiplication by zero: `parse("5 * 0")` → `0`
- Negative multiplication: `parse("-3 * 4")` → `-12`

**FR-1.4: Division** ⭐ NEW
- Basic division: `parse("10 / 2")` → `5.0`
- Decimal results: `parse("7 / 2")` → `3.5`
- Division by zero: `parse("5 / 0")` → `ZeroDivisionError`
- Negative division: `parse("-10 / 2")` → `-5.0`

**FR-1.5: Operator Precedence** ⭐ NEW
- Multiplication before addition: `parse("2 + 3 * 4")` → `14` (not 20)
- Division before subtraction: `parse("10 - 6 / 2")` → `7.0` (not 2)
- Mixed operations: `parse("2 + 3 * 4 - 5")` → `9`
- Left-to-right same precedence: `parse("10 / 2 * 3")` → `15.0`

**FR-1.6: Shunting Yard Algorithm** ⭐ NEW
- Industry-standard parser (Dijkstra, 1961)
- Three-phase architecture: Tokenize → Infix-to-Postfix → Evaluate
- Handles operator precedence correctly
- Extensible for future features

#### ✅ FR-2: Parentheses Support (COMPLETE) ⭐ NEW

**FR-2.1: Basic Parentheses**
- Override precedence: `parse("(2 + 3) * 4")` → `20`
- Complex expressions: `parse("10 / (2 + 3)")` → `2.0`
- Multiple groups: `parse("(10 - 4) * (3 + 2)")` → `30`

**FR-2.2: Nested Parentheses**
- Multiple levels: `parse("((2 + 3) * 4)")` → `20`
- Deep nesting: `parse("(2 * (3 + 4))")` → `14`
- Complex nesting: `parse("((10 - 2) / (3 - 1))")` → `4.0`

**FR-2.3: Error Handling**
- Mismatched parentheses detected
- Clear error messages: `ValueError: "Mismatched parentheses"`

#### ✅ FR-3: Number Format Support (COMPLETE)

**FR-3.1: Integer Numbers**
- Positive integers: `parse("42")` → `42`
- Large numbers: `parse("100 + 50")` → `150`

**FR-3.2: Floating-Point Numbers**
- Decimals: `parse("3.14")` → `3.14`
- Mixed with operations: `parse("2.5 * 4")` → `10.0`

**FR-3.3: Negative Numbers**
- At start: `parse("-5 + 3")` → `-2`
- After operators: `parse("5 + -3")` → `2`
- Double negatives: `parse("-10 * -2")` → `20`

#### ✅ FR-5: Command Line Interface (COMPLETE) ⭐ NEW

**FR-5.1: Interactive Mode (REPL)**
```bash
$ python -m src.cli
Mathematical Formula Parser v1.0.0
Type 'help' for instructions, 'exit' to quit.

calc> 2 + 3 * 4
Result: 14

calc> (2 + 3) * 4
Result: 20

calc> debug on
Debug mode enabled

calc> exit
Goodbye!
```

**FR-5.2: Single Expression Mode**
```bash
$ python -m src.cli "5 * 6"
30

$ python -m src.cli "2 + 3 * 4"
14
```

**FR-5.3: Help and Version**
```bash
$ python -m src.cli --help
$ python -m src.cli --version
```

**Enhanced Logging Features:**
- `--debug` or `--trace` flags for detailed output
- `--log-file PATH` to save logs
- Interactive commands: `debug on`, `debug off`, `trace <expression>`

#### ✅ Non-Functional Requirements (ALL COMPLETE)

**NFR-1: Input Validation**
- Empty expression detection
- Invalid character validation with specific feedback

**NFR-2: Error Handling**
- Clear, actionable error messages
- No exposed stack traces in CLI

**NFR-3: Performance**
- O(n) tokenization and evaluation
- Efficient Shunting Yard implementation

**NFR-4: Code Quality**
- Pylint score: 10.00/10
- Type hints on all public functions
- Comprehensive docstrings

**NFR-5: API Design**
- Simple `parse()` function interface
- Clear separation of concerns

**NFR-6: Logging and Traceability**
- DEBUG, INFO, ERROR level logging
- Configurable via CLI flags
- Detailed trace mode available

**NFR-7: Architecture Constraints**
- Shunting Yard algorithm mandated
- Three-phase processing enforced
- Functions < 50 lines for maintainability

## Installation

1. **Clone the repository**
2. **Set up virtual environment**:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # On Windows
   source .venv/bin/activate  # On Linux/Mac
   ```
3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### As a Python Library

```python
from src.parser import parse

# Basic operations
parse("2 + 3")              # → 5
parse("10 - 4")             # → 6
parse("5 * 6")              # → 30
parse("10 / 2")             # → 5.0

# Operator precedence
parse("2 + 3 * 4")          # → 14 (multiplication first)
parse("10 - 6 / 2")         # → 7.0 (division first)

# Parentheses
parse("(2 + 3) * 4")        # → 20
parse("((2 + 3) * 4) + 5")  # → 25

# Complex expressions
parse("2 + 3 * 4 - 5 / 2")  # → 11.5
parse("(10 - 2) * (5 + 3)") # → 64

# Negative numbers
parse("-5 + 3")             # → -2
parse("-3 * -4")            # → 12

# Floating-point numbers
parse("3.14 * 2")           # → 6.28
parse("7 / 2")              # → 3.5
```

### Command Line Interface

**Interactive Mode (REPL):**
```bash
python -m src.cli
```

**Single Expression:**
```bash
python -m src.cli "2 + 3 * 4"
python -m src.cli "(2 + 3) * 4"
```

**With Debug Logging:**
```bash
python -m src.cli --debug "2 + 3 * 4"
python -m src.cli --trace "(2 + 3) * 4"
```

**Save Logs to File:**
```bash
python -m src.cli --log-file output.log "10 / 2"
```

**Help and Version:**
```bash
python -m src.cli --help
python -m src.cli --version
```

## Running Tests

### Run all tests
```bash
pytest tests/ -v
```

### Run specific test files
```bash
pytest tests/test_parser.py -v     # Parser tests (94 tests)
pytest tests/test_cli.py -v        # CLI tests (31 tests)
```

### Run specific test class
```bash
pytest tests/test_parser.py::TestMultiplication -v
pytest tests/test_parser.py::TestInfixToPostfix -v
pytest tests/test_cli.py::TestInteractiveMode -v
```

### Run with coverage
```bash
pytest tests/ --cov=src --cov-report=term-missing
pytest tests/ --cov=src --cov-report=html  # HTML report
```

## Test Results

**Status**: ✅ ALL 125 TESTS PASSING

```
Tests: 125 passed (100% pass rate)
  - Parser tests: 94 passed
    • Addition: 10 tests
    • Subtraction: 10 tests
    • Multiplication: 13 tests
    • Mixed operations: 8 tests
    • Input validation: 3 tests
    • Logging: 10 tests
    • Tokenize: 16 tests
    • Infix→Postfix: 13 tests
    • Evaluate Postfix: 11 tests
  - CLI tests: 31 passed
    • Single expression mode: 6 tests
    • Interactive mode: 9 tests
    • Help/Version: 4 tests
    • Evaluate function: 4 tests
    • Logging flags: 8 tests

Code Quality:
  - Pylint: 10.00/10
  - Test Coverage: 95%+
  - Type Hints: 100% on public functions
```

### Test Categories Breakdown

**Parser Core (94 tests):**
- ✅ Arithmetic operations (all 4 operators)
- ✅ Operator precedence (PEMDAS/BODMAS)
- ✅ Parentheses (basic and nested)
- ✅ Tokenization (17 edge cases)
- ✅ Shunting Yard algorithm
- ✅ RPN evaluation
- ✅ Error handling
- ✅ Logging and traceability

**CLI Interface (31 tests):**
- ✅ Interactive REPL mode
- ✅ Single expression mode
- ✅ Help and version flags
- ✅ Debug/trace modes
- ✅ Log file output
- ✅ Error handling
- ✅ Exit codes

## Code Quality Metrics

- ✅ **Test Coverage**: 95%+ (Target: >90%)
- ✅ **Pylint Score**: 10.00/10 (Target: ≥8.0)
- ✅ **Test Pass Rate**: 100% (125/125 tests)
- ✅ **Type Hints**: 100% on public functions
- ✅ **Docstrings**: Complete with examples
- ✅ **PEP 8 Compliance**: Fully compliant

## Architecture

### Shunting Yard Algorithm (FR-1.6)

The parser uses **Dijkstra's Shunting Yard Algorithm** (1961) - an industry-standard approach for calculator-style parsers.

**Three-Phase Architecture:**

1. **Tokenization** (`tokenize()`)
   - Converts string → Token objects
   - Handles numbers, operators, parentheses
   - Detects negative numbers vs. subtraction

2. **Infix to Postfix** (`infix_to_postfix()`)
   - Converts infix notation → postfix (RPN)
   - Implements operator precedence
   - Handles parentheses correctly

3. **Evaluation** (`evaluate_postfix()`)
   - Stack-based RPN evaluation
   - Performs actual calculations
   - Handles division by zero

**Example Flow:**
```
Input: "(2 + 3) * 4"
  ↓ tokenize()
Tokens: [(, 2, +, 3, ), *, 4]
  ↓ infix_to_postfix()
Postfix: [2, 3, +, 4, *]
  ↓ evaluate_postfix()
Result: 20
```

## Acceptance Criteria Validation

All implemented requirements meet acceptance criteria:

1. ✅ All test cases pass (100% pass rate - 125/125)
2. ✅ Test coverage ≥ 95%
3. ✅ Code documented with comprehensive docstrings
4. ✅ No linting errors (Pylint 10.00/10)
5. ✅ Examples from requirements execute correctly
6. ✅ Edge cases handled (negatives, decimals, precedence)
7. ✅ Error cases raise appropriate exceptions with clear messages
8. ✅ Logging implemented at all levels (DEBUG, INFO, ERROR)
9. ✅ CLI fully functional with interactive and single-expression modes

## Project Structure

```
AI_Coder/
├── system_prompt.md          # Role definition for LLM developers
├── REQUIREMENTS.md           # Detailed functional requirements (870 lines)
├── requirements.txt          # Python dependencies
├── README.md                 # This file
├── src/
│   ├── __init__.py          # Package version
│   ├── parser.py            # Main parser (Shunting Yard implementation)
│   └── cli.py               # Command-line interface (REPL + single mode)
└── tests/
    ├── __init__.py
    ├── test_parser.py       # Parser test suite (94 tests)
    └── test_cli.py          # CLI test suite (31 tests)
```

## What's Missing (Future Features)

Only **3 features** remain from REQUIREMENTS.md, all marked as **"Future Phase"**:

### FR-4: Advanced Operations (Not Yet Started)

**FR-4.1: Exponentiation**
- Would add `**` or `^` operator
- Example: `parse("2 ** 3")` → `8`

**FR-4.2: Modulo Operation**
- Would add `%` operator
- Example: `parse("10 % 3")` → `1`

**FR-4.3: Mathematical Functions**
- Would add function parser (sqrt, sin, cos, etc.)
- Example: `parse("sqrt(16)")` → `4.0`

**Implementation Status**: 25/28 requirements complete (89%)

## Next Steps

### Ready to Implement
- ✅ **All Phase 1 features** complete (Basic arithmetic)
- ✅ **All Phase 2 features** complete (Parentheses, number formats)
- ✅ **All Phase 3 features** complete (CLI interface)

### Future Enhancements (Phase 4)
- ⏳ FR-4.1: Exponentiation (`**` or `^`)
- ⏳ FR-4.2: Modulo operation (`%`)
- ⏳ FR-4.3: Mathematical functions (sqrt, sin, cos, log, etc.)

See `REQUIREMENTS.md` for detailed specifications.

## Development Guidelines

This project follows **strict TDD (Test-Driven Development)** methodology:

1. 🔴 **Red**: Write failing tests first
2. 🟢 **Green**: Write minimal code to pass tests
3. 🔵 **Refactor**: Improve code while keeping tests green

### Key Principles

- **Test First**: No production code without a failing test
- **Incremental**: Small, focused changes
- **Refactor Fearlessly**: 100% test coverage enables safe refactoring
- **Clean Code**: Pylint 10/10, comprehensive docstrings, type hints
- **Requirements Traceability**: Every feature maps to REQUIREMENTS.md

### Code Quality Standards

- **Pylint**: Must score ≥8.0 (currently 10.00/10)
- **Test Coverage**: Must be >90% (currently 95%+)
- **Type Hints**: Required on all public functions
- **Docstrings**: Required with examples
- **Function Length**: <50 lines per function (NFR-7.4)
- **Complexity**: Minimize branches and nesting

See `system_prompt.md` for complete development guidelines.

## Contributing

This is a demonstration project for TDD methodology. Key files:
- `REQUIREMENTS.md` - Authoritative feature specifications
- `system_prompt.md` - Development guidelines for LLM agents
- `tests/` - Comprehensive test suite (125 tests)

## License

This is a demonstration project for Test-Driven Development methodology.

---

## Quick Reference

### Common Commands
```bash
# Run the calculator (interactive)
python -m src.cli

# Evaluate an expression
python -m src.cli "2 + 3 * 4"

# Run tests
pytest tests/ -v

# Check code quality
pylint src/

# Get help
python -m src.cli --help
```

### Example Expressions
```python
parse("2 + 3")                  # → 5
parse("10 - 4")                 # → 6
parse("5 * 6")                  # → 30
parse("10 / 2")                 # → 5.0
parse("2 + 3 * 4")              # → 14
parse("(2 + 3) * 4")            # → 20
parse("((2 + 3) * 4) + 5")      # → 25
parse("-5 + 3")                 # → -2
parse("2.5 * 4")                # → 10.0
```

**For detailed requirements and specifications, see `REQUIREMENTS.md`**
