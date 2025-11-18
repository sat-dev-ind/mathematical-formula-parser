"""
Mathematical Formula Parser Module.

This module provides functionality to parse and evaluate mathematical expressions.
Currently implements:
- FR-1.1: Addition operations
- FR-1.2: Subtraction operations
- FR-1.3: Multiplication operations
- FR-1.4: Division operations
- FR-1.5: Operator precedence
- FR-1.6: Shunting Yard Algorithm
- NFR-6: Logging and Traceability
"""

import logging
from enum import Enum
from typing import List
from collections import namedtuple

# Configure logger for this module
logger = logging.getLogger(__name__)


# Implements FR-1.6, NFR-7: Token structure
class TokenType(Enum):
    """
    Token types for mathematical expressions.

    Implements NFR-7.5: Consistency in Token Handling
    """

    NUMBER = "NUMBER"
    OPERATOR = "OPERATOR"
    LPAREN = "LPAREN"
    RPAREN = "RPAREN"


# Implements FR-1.6, NFR-7: Token data structure
Token = namedtuple("Token", ["type", "value"])


def _parse_number(expression: str, start: int) -> tuple[str, int]:
    """
    Extract a number from the expression starting at given index.

    Args:
        expression: The expression string
        start: Starting index

    Returns:
        Tuple of (number_string, next_index)
    """
    num_str = ""
    i = start
    while i < len(expression) and (expression[i].isdigit() or expression[i] == '.'):
        num_str += expression[i]
        i += 1
    return num_str, i


def _is_unary_minus(tokens: List[Token]) -> bool:
    """
    Determine if a minus sign is unary (negative number) vs binary (subtraction).

    Args:
        tokens: List of tokens parsed so far

    Returns:
        True if this is a negative number, False if subtraction operator
    """
    return not tokens or tokens[-1].type in [TokenType.OPERATOR, TokenType.LPAREN]


def tokenize(expression: str) -> List[Token]:
    """
    Implements FR-1.6.1: Tokenize a mathematical expression.

    Converts an infix expression string into a list of Token objects.
    Handles multi-digit numbers, decimals, negative numbers, operators,
    and parentheses.

    Args:
        expression: Mathematical expression string (e.g., "2 + 3 * 4")

    Returns:
        List of Token objects representing the expression

    Raises:
        ValueError: If expression is empty or contains invalid characters

    Examples:
        >>> tokenize("2 + 3")
        [Token(type=TokenType.NUMBER, value=2.0),
         Token(type=TokenType.OPERATOR, value='+'),
         Token(type=TokenType.NUMBER, value=3.0)]
    """
    logger.debug("Tokenizing expression: %s", expression)

    # NFR-1: Validate input
    if not expression or not expression.strip():
        raise ValueError("Empty expression")

    tokens = []
    i = 0
    expression = expression.strip()

    while i < len(expression):
        char = expression[i]

        # Skip whitespace
        if char.isspace():
            i += 1

        # Handle numbers
        elif char.isdigit() or char == '.':
            num_str, i = _parse_number(expression, i)
            tokens.append(Token(TokenType.NUMBER, float(num_str)))

        # Handle minus (negative number or subtraction)
        elif char == '-' and _is_unary_minus(tokens):
            i += 1
            # Skip whitespace after minus
            while i < len(expression) and expression[i].isspace():
                i += 1
            num_str, i = _parse_number(expression, i)
            tokens.append(Token(TokenType.NUMBER, float("-" + num_str)))

        # Handle operators
        elif char in ['+', '-', '*', '/']:
            tokens.append(Token(TokenType.OPERATOR, char))
            i += 1

        # Handle parentheses
        elif char == '(':
            tokens.append(Token(TokenType.LPAREN, '('))
            i += 1
        elif char == ')':
            tokens.append(Token(TokenType.RPAREN, ')'))
            i += 1

        # Invalid character
        else:
            raise ValueError(f"Invalid character: {char}")

    logger.debug("Tokenized into %d tokens: %s", len(tokens), tokens)
    return tokens


def infix_to_postfix(tokens: List[Token]) -> List[Token]:
    """
    Implements FR-1.6.2: Convert infix tokens to postfix using Shunting Yard algorithm.

    Converts a list of tokens in infix notation to postfix (RPN) notation.
    Handles operator precedence and parentheses.

    Args:
        tokens: List of Token objects in infix notation

    Returns:
        List of Token objects in postfix notation

    Raises:
        ValueError: If parentheses are mismatched

    Examples:
        >>> tokens = [Token(NUMBER, 2), Token(OPERATOR, '+'), Token(NUMBER, 3)]
        >>> infix_to_postfix(tokens)
        [Token(NUMBER, 2), Token(NUMBER, 3), Token(OPERATOR, '+')]
    """
    logger.debug("Converting %d tokens from infix to postfix", len(tokens))

    # Define operator precedence per FR-1.6
    precedence = {'+': 1, '-': 1, '*': 2, '/': 2}

    output = []
    operator_stack = []

    for token in tokens:
        if token.type == TokenType.NUMBER:
            # Numbers go directly to output
            output.append(token)

        elif token.type == TokenType.OPERATOR:
            # Pop operators with higher or equal precedence
            while (operator_stack and
                   operator_stack[-1].type == TokenType.OPERATOR and
                   precedence.get(operator_stack[-1].value, 0) >= precedence.get(token.value, 0)):
                output.append(operator_stack.pop())
            operator_stack.append(token)

        elif token.type == TokenType.LPAREN:
            # Left parenthesis goes on stack
            operator_stack.append(token)

        elif token.type == TokenType.RPAREN:
            # Pop until matching left parenthesis
            while operator_stack and operator_stack[-1].type != TokenType.LPAREN:
                output.append(operator_stack.pop())

            if not operator_stack:
                raise ValueError("Mismatched parentheses: extra right parenthesis")

            # Remove the left parenthesis
            operator_stack.pop()

    # Pop remaining operators
    while operator_stack:
        if operator_stack[-1].type == TokenType.LPAREN:
            raise ValueError("Mismatched parentheses: unclosed left parenthesis")
        output.append(operator_stack.pop())

    logger.debug("Converted to postfix: %d tokens", len(output))
    return output


def evaluate_postfix(postfix: List[Token]) -> float:
    """
    Implements FR-1.6.3: Evaluate postfix (RPN) expression.

    Uses a stack-based algorithm to evaluate postfix notation.

    Args:
        postfix: List of Token objects in postfix notation

    Returns:
        Numeric result of the expression

    Raises:
        ZeroDivisionError: If division by zero is attempted
        ValueError: If postfix expression is invalid

    Examples:
        >>> postfix = [Token(NUMBER, 2), Token(NUMBER, 3), Token(OPERATOR, '+')]
        >>> evaluate_postfix(postfix)
        5.0
    """
    logger.debug("Evaluating postfix expression with %d tokens", len(postfix))

    stack = []

    for token in postfix:
        if token.type == TokenType.NUMBER:
            # Push numbers onto the stack
            stack.append(token.value)

        elif token.type == TokenType.OPERATOR:
            # Pop two operands for binary operator
            if len(stack) < 2:
                raise ValueError("Invalid postfix expression: insufficient operands")

            right = stack.pop()
            left = stack.pop()

            # Perform the operation
            if token.value == '+':
                result = left + right
            elif token.value == '-':
                result = left - right
            elif token.value == '*':
                result = left * right
            elif token.value == '/':
                if right == 0:
                    raise ZeroDivisionError("Division by zero is not allowed")
                result = left / right
            else:
                raise ValueError(f"Unknown operator: {token.value}")

            stack.append(result)

    if len(stack) != 1:
        raise ValueError("Invalid postfix expression: too many operands")

    result = stack[0]
    logger.debug("Postfix evaluation result: %s", result)
    return result


def parse(expression: str) -> float:
    """
    Parse and evaluate a mathematical expression using Shunting Yard algorithm.

    Supports:
    - FR-1.1: Addition operations
    - FR-1.2: Subtraction operations
    - FR-1.3: Multiplication operations (NEW)
    - FR-1.4: Division operations (NEW)
    - FR-1.6: Shunting Yard algorithm with operator precedence and parentheses

    Args:
        expression (str): A mathematical expression as a string.
                         Example: "2 + 3", "10 - 4", "5 * 6", "10 / 2", "(2 + 3) * 4"

    Returns:
        float: The evaluated result of the expression.

    Raises:
        ValueError: If the expression is empty or invalid.
        ZeroDivisionError: If division by zero is attempted.

    Examples:
        >>> parse("2 + 3")
        5
        >>> parse("10 - 4")
        6
        >>> parse("5 * 6")
        30
        >>> parse("10 / 2")
        5.0
        >>> parse("2 + 3 * 4")
        14
        >>> parse("(2 + 3) * 4")
        20
    """
    # Implements NFR-6.2: DEBUG level - Log input expression
    logger.debug("Input expression: '%s'", expression)

    # Implements NFR-6.2: INFO level - Log operation start
    logger.info("Parsing expression: '%s'", expression)

    # Implements NFR-1: Input Validation (delegated to tokenize)
    # Implements FR-1.6: Three-phase processing
    try:
        # Phase 1: Tokenization
        tokens = tokenize(expression)

        # Phase 2: Infix to Postfix conversion (Shunting Yard)
        postfix = infix_to_postfix(tokens)

        # Phase 3: Postfix evaluation
        result = evaluate_postfix(postfix)

    except (ValueError, ZeroDivisionError) as e:
        logger.error("Error processing expression: %s", str(e))
        raise

    # Implements NFR-6.2: DEBUG level - Log final result
    logger.debug("Final result: %s", result)

    # Implements NFR-6.2: INFO level - Log operation complete
    logger.info("Result: %s", result)

    # Return as int if it's a whole number, otherwise float
    if result.is_integer():
        return int(result)
    return result
