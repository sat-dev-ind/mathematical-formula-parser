"""
Test suite for Mathematical Formula Parser.

This module contains tests for the parser functionality,
organized by functional requirements from REQUIREMENTS.md.
"""

import logging
import pytest
from src.parser import parse, tokenize, infix_to_postfix, evaluate_postfix, Token, TokenType




class TestAddition:
    """
    Test cases for FR-1.1: Addition

    Tests cover:
    - Basic addition operations
    - Floating-point addition
    - Negative number addition
    - Multiple addition operations
    """

    # Implements FR-1.1: Addition - Happy Path Tests
    def test_simple_addition(self):
        """Test basic addition: 2 + 3 = 5"""
        assert parse("2 + 3") == 5

    def test_larger_numbers_addition(self):
        """Test addition with larger numbers: 10 + 25 = 35"""
        assert parse("10 + 25") == 35

    def test_floating_point_addition(self):
        """Test floating-point addition: 1.5 + 2.5 = 4.0"""
        assert parse("1.5 + 2.5") == 4.0

    # Implements FR-1.1: Addition - Edge Cases
    def test_addition_with_negative_numbers(self):
        """Test addition with negative numbers: -5 + 3 = -2"""
        assert parse("-5 + 3") == -2

    def test_multiple_additions(self):
        """Test multiple addition operations: 1 + 2 + 3 = 6"""
        assert parse("1 + 2 + 3") == 6

    def test_addition_with_spaces(self):
        """Test that whitespace is handled correctly"""
        assert parse("  2   +   3  ") == 5

    def test_addition_zero(self):
        """Test addition with zero: 5 + 0 = 5"""
        assert parse("5 + 0") == 5

    def test_multiple_additions_complex(self):
        """Test complex multiple additions: 1 + 2 + 3 + 4 + 5 = 15"""
        assert parse("1 + 2 + 3 + 4 + 5") == 15

    def test_negative_plus_negative(self):
        """Test two negative numbers: -5 + -3 = -8"""
        assert parse("-5 + -3") == -8

    def test_large_numbers_addition(self):
        """Test addition with large numbers: 1000 + 2000 = 3000"""
        assert parse("1000 + 2000") == 3000


class TestSubtraction:
    """
    Test cases for FR-1.2: Subtraction

    Tests cover:
    - Basic subtraction operations
    - Floating-point subtraction
    - Negative result subtraction
    - Multiple subtraction operations
    """

    # Implements FR-1.2: Subtraction - Happy Path Tests
    def test_simple_subtraction(self):
        """Test basic subtraction: 10 - 4 = 6"""
        assert parse("10 - 4") == 6

    def test_negative_result_subtraction(self):
        """Test subtraction with negative result: 5 - 8 = -3"""
        assert parse("5 - 8") == -3

    def test_floating_point_subtraction(self):
        """Test floating-point subtraction: 10.5 - 2.3 = 8.2"""
        result = parse("10.5 - 2.3")
        assert abs(result - 8.2) < 0.0001  # Handle floating-point precision

    # Implements FR-1.2: Subtraction - Edge Cases
    def test_negative_result_edge_case(self):
        """Test edge case negative result: 3 - 7 = -4"""
        assert parse("3 - 7") == -4

    def test_multiple_subtractions(self):
        """Test multiple subtraction operations: 10 - 3 - 2 = 5"""
        assert parse("10 - 3 - 2") == 5

    def test_subtraction_with_spaces(self):
        """Test that whitespace is handled correctly"""
        assert parse("  10   -   4  ") == 6

    def test_subtraction_zero(self):
        """Test subtraction with zero: 5 - 0 = 5"""
        assert parse("5 - 0") == 5

    def test_zero_minus_number(self):
        """Test zero minus a number: 0 - 5 = -5"""
        assert parse("0 - 5") == -5

    def test_subtract_negative_number(self):
        """Test subtracting a negative number: 5 - -3 = 8"""
        assert parse("5 - -3") == 8

    def test_large_numbers_subtraction(self):
        """Test subtraction with large numbers: 2000 - 1000 = 1000"""
        assert parse("2000 - 1000") == 1000


class TestMixedOperations:
    """
    Test cases for combining FR-1.1 (Addition) and FR-1.2 (Subtraction)

    Tests cover:
    - Mixed addition and subtraction operations
    - Left-to-right evaluation
    - Complex expressions with both operators
    """

    def test_addition_then_subtraction(self):
        """Test addition followed by subtraction: 5 + 3 - 2 = 6"""
        assert parse("5 + 3 - 2") == 6

    def test_subtraction_then_addition(self):
        """Test subtraction followed by addition: 10 - 3 + 2 = 9"""
        assert parse("10 - 3 + 2") == 9

    def test_multiple_mixed_operations(self):
        """Test multiple mixed operations: 1 + 2 - 3 + 4 - 5 = -1"""
        assert parse("1 + 2 - 3 + 4 - 5") == -1

    def test_complex_mixed_expression(self):
        """Test complex expression: 100 - 20 + 5 - 10 + 25 = 100"""
        assert parse("100 - 20 + 5 - 10 + 25") == 100

    def test_mixed_with_negative_numbers(self):
        """Test mixed operations with negative numbers: -5 + 10 - 3 = 2"""
        assert parse("-5 + 10 - 3") == 2

    def test_mixed_with_floating_point(self):
        """Test mixed operations with floats: 10.5 + 2.3 - 5.8 = 7.0"""
        result = parse("10.5 + 2.3 - 5.8")
        assert abs(result - 7.0) < 0.0001

    def test_alternating_operations(self):
        """Test alternating add/subtract: 0 + 1 - 2 + 3 - 4 + 5 = 3"""
        assert parse("0 + 1 - 2 + 3 - 4 + 5") == 3

    def test_mixed_with_double_negative(self):
        """Test mixed with double negative: 5 + 3 - -2 = 10"""
        assert parse("5 + 3 - -2") == 10


class TestInputValidation:
    """
    Test cases for NFR-1: Input Validation

    Tests cover:
    - Empty expression handling
    - Invalid character handling
    """

    def test_empty_string(self):
        """Test that empty string raises ValueError"""
        with pytest.raises(ValueError, match="Empty expression"):
            parse("")

    def test_whitespace_only(self):
        """Test that whitespace-only string raises ValueError"""
        with pytest.raises(ValueError, match="Empty expression"):
            parse("   ")

    def test_invalid_number_format(self):
        """Test that invalid number format raises ValueError"""
        with pytest.raises(ValueError, match="Invalid character"):
            parse("2 + abc")


class TestLogging:
    """
    Test cases for NFR-6: Logging and Traceability

    Tests cover:
    - DEBUG level logging (input, normalization, tokenization, evaluation, result)
    - INFO level logging (expression and result)
    - WARNING level logging
    - ERROR level logging
    - Log message format and content
    """

    def test_debug_logs_input_expression(self, caplog):
        """Test that DEBUG level logs the input expression"""
        with caplog.at_level(logging.DEBUG, logger="src.parser"):
            parse("2 + 3")

        # Check that input expression is logged
        assert any(
            "Input expression: '2 + 3'" in record.message for record in caplog.records
        )

    def test_debug_logs_normalization(self, caplog):
        """Test that DEBUG level logs tokenization (normalization now happens inside tokenize)"""
        with caplog.at_level(logging.DEBUG, logger="src.parser"):
            parse("5 - -3")

        # Check that tokenization is logged (which handles negative numbers)
        assert any(
            "Tokenizing expression:" in record.message for record in caplog.records
        )

    def test_debug_logs_tokenization(self, caplog):
        """Test that DEBUG level logs tokenization results"""
        with caplog.at_level(logging.DEBUG, logger="src.parser"):
            parse("2 + 3")

        # Check that tokenization is logged
        assert any("Tokenized into" in record.message for record in caplog.records)

    def test_debug_logs_evaluation_steps(self, caplog):
        """Test that DEBUG level logs each evaluation step"""
        with caplog.at_level(logging.DEBUG, logger="src.parser"):
            parse("2 + 3 - 1")

        # Check that evaluation steps are logged
        assert any("Evaluating postfix expression" in record.message for record in caplog.records)

    def test_debug_logs_final_result(self, caplog):
        """Test that DEBUG level logs the final result"""
        with caplog.at_level(logging.DEBUG, logger="src.parser"):
            parse("2 + 3")

        # Check that final result is logged
        assert any("Final result: 5" in record.message for record in caplog.records)

    def test_info_logs_summary(self, caplog):
        """Test that INFO level logs expression and result summary"""
        with caplog.at_level(logging.INFO):
            parse("10 + 5")

        # Check for INFO level logs
        info_messages = [
            record.message for record in caplog.records if record.levelname == "INFO"
        ]
        assert len(info_messages) > 0

    def test_error_logs_invalid_input(self, caplog):
        """Test that ERROR level logs invalid input"""
        with caplog.at_level(logging.ERROR):
            try:
                parse("abc")
            except ValueError:
                pass

        # Check that error is logged
        assert any(record.levelname == "ERROR" for record in caplog.records)

    def test_error_logs_empty_expression(self, caplog):
        """Test that ERROR level logs empty expression"""
        with caplog.at_level(logging.ERROR):
            try:
                parse("")
            except ValueError:
                pass

        # Check that error is logged
        assert any(record.levelname == "ERROR" for record in caplog.records)

    def test_debug_disabled_no_debug_logs(self, caplog):
        """Test that DEBUG logs are not shown when level is INFO"""
        with caplog.at_level(logging.INFO):
            parse("2 + 3")

        # Check that no DEBUG level logs are present
        debug_messages = [
            record for record in caplog.records if record.levelname == "DEBUG"
        ]
        assert len(debug_messages) == 0

    def test_log_message_format(self, caplog):
        """Test that log messages follow expected format"""
        with caplog.at_level(logging.DEBUG):
            parse("5 + 10")

        # Verify log records exist and have expected attributes
        assert len(caplog.records) > 0
        for record in caplog.records:
            assert hasattr(record, "levelname")
            assert hasattr(record, "message")
            assert record.levelname in ["DEBUG", "INFO", "WARNING", "ERROR"]


class TestTokenize:
    """
    Test cases for FR-1.6.1: Tokenization
    
    Tests cover:
    - Multi-digit numbers
    - Decimal numbers
    - Negative numbers at various positions
    - All operators (+, -, *, /)
    - Parentheses
    - Invalid characters
    - Edge cases (empty, whitespace-only)
    
    Minimum 15 test cases as per FR-1.6 requirements
    """
    
    # Implements FR-1.6.1: Tokenizer - Happy Path Tests
    def test_tokenize_simple_addition(self):
        """Test tokenizing simple addition: '2 + 3'"""
        tokens = tokenize("2 + 3")
        expected = [
            Token(TokenType.NUMBER, 2.0),
            Token(TokenType.OPERATOR, "+"),
            Token(TokenType.NUMBER, 3.0),
        ]
        assert tokens == expected
    
    def test_tokenize_multi_digit_numbers(self):
        """Test tokenizing multi-digit numbers: '123 + 456'"""
        tokens = tokenize("123 + 456")
        expected = [
            Token(TokenType.NUMBER, 123.0),
            Token(TokenType.OPERATOR, "+"),
            Token(TokenType.NUMBER, 456.0),
        ]
        assert tokens == expected
    
    def test_tokenize_decimal_numbers(self):
        """Test tokenizing decimal numbers: '3.14 + 2.5'"""
        tokens = tokenize("3.14 + 2.5")
        expected = [
            Token(TokenType.NUMBER, 3.14),
            Token(TokenType.OPERATOR, "+"),
            Token(TokenType.NUMBER, 2.5),
        ]
        assert tokens == expected
    
    def test_tokenize_negative_number_at_start(self):
        """Test tokenizing negative number at start: '-5 + 3'"""
        tokens = tokenize("-5 + 3")
        expected = [
            Token(TokenType.NUMBER, -5.0),
            Token(TokenType.OPERATOR, "+"),
            Token(TokenType.NUMBER, 3.0),
        ]
        assert tokens == expected
    
    def test_tokenize_negative_after_operator(self):
        """Test tokenizing negative number after operator: '10 * -2'"""
        tokens = tokenize("10 * -2")
        expected = [
            Token(TokenType.NUMBER, 10.0),
            Token(TokenType.OPERATOR, "*"),
            Token(TokenType.NUMBER, -2.0),
        ]
        assert tokens == expected
    
    def test_tokenize_multiplication(self):
        """Test tokenizing multiplication: '5 * 6'"""
        tokens = tokenize("5 * 6")
        expected = [
            Token(TokenType.NUMBER, 5.0),
            Token(TokenType.OPERATOR, "*"),
            Token(TokenType.NUMBER, 6.0),
        ]
        assert tokens == expected
    
    def test_tokenize_division(self):
        """Test tokenizing division: '10 / 2'"""
        tokens = tokenize("10 / 2")
        expected = [
            Token(TokenType.NUMBER, 10.0),
            Token(TokenType.OPERATOR, "/"),
            Token(TokenType.NUMBER, 2.0),
        ]
        assert tokens == expected
    
    def test_tokenize_all_operators(self):
        """Test tokenizing all operators: '2 + 3 - 4 * 5 / 6'"""
        tokens = tokenize("2 + 3 - 4 * 5 / 6")
        assert len(tokens) == 9  # 5 numbers + 4 operators
        assert tokens[0] == Token(TokenType.NUMBER, 2.0)
        assert tokens[1] == Token(TokenType.OPERATOR, "+")
        assert tokens[2] == Token(TokenType.NUMBER, 3.0)
        assert tokens[3] == Token(TokenType.OPERATOR, "-")
        assert tokens[4] == Token(TokenType.NUMBER, 4.0)
        assert tokens[5] == Token(TokenType.OPERATOR, "*")
        assert tokens[6] == Token(TokenType.NUMBER, 5.0)
        assert tokens[7] == Token(TokenType.OPERATOR, "/")
        assert tokens[8] == Token(TokenType.NUMBER, 6.0)
    
    def test_tokenize_parentheses(self):
        """Test tokenizing parentheses: '(2 + 3) * 4'"""
        tokens = tokenize("(2 + 3) * 4")
        expected = [
            Token(TokenType.LPAREN, "("),
            Token(TokenType.NUMBER, 2.0),
            Token(TokenType.OPERATOR, "+"),
            Token(TokenType.NUMBER, 3.0),
            Token(TokenType.RPAREN, ")"),
            Token(TokenType.OPERATOR, "*"),
            Token(TokenType.NUMBER, 4.0),
        ]
        assert tokens == expected
    
    def test_tokenize_no_whitespace(self):
        """Test tokenizing without whitespace: '2+3*4'"""
        tokens = tokenize("2+3*4")
        expected = [
            Token(TokenType.NUMBER, 2.0),
            Token(TokenType.OPERATOR, "+"),
            Token(TokenType.NUMBER, 3.0),
            Token(TokenType.OPERATOR, "*"),
            Token(TokenType.NUMBER, 4.0),
        ]
        assert tokens == expected
    
    def test_tokenize_negative_after_parenthesis(self):
        """Test tokenizing negative after parenthesis: '(-5 + 3)'"""
        tokens = tokenize("(-5 + 3)")
        expected = [
            Token(TokenType.LPAREN, "("),
            Token(TokenType.NUMBER, -5.0),
            Token(TokenType.OPERATOR, "+"),
            Token(TokenType.NUMBER, 3.0),
            Token(TokenType.RPAREN, ")"),
        ]
        assert tokens == expected
    
    # Implements FR-1.6.1: Tokenizer - Edge Cases
    def test_tokenize_extra_whitespace(self):
        """Test tokenizing with extra whitespace: '  2   +   3  '"""
        tokens = tokenize("  2   +   3  ")
        expected = [
            Token(TokenType.NUMBER, 2.0),
            Token(TokenType.OPERATOR, "+"),
            Token(TokenType.NUMBER, 3.0),
        ]
        assert tokens == expected
    
    # Implements FR-1.6.1: Tokenizer - Error Cases
    def test_tokenize_empty_string(self):
        """Test that empty string raises ValueError"""
        with pytest.raises(ValueError, match="Empty expression"):
            tokenize("")
    
    def test_tokenize_whitespace_only(self):
        """Test that whitespace-only string raises ValueError"""
        with pytest.raises(ValueError, match="Empty expression"):
            tokenize("   ")
    
    def test_tokenize_invalid_characters(self):
        """Test that invalid characters raise ValueError"""
        with pytest.raises(ValueError, match="Invalid character"):
            tokenize("2 + abc")
    
    def test_tokenize_nested_parentheses(self):
        """Test tokenizing nested parentheses: '((2 + 3) * 4)'"""
        tokens = tokenize("((2 + 3) * 4)")
        expected = [
            Token(TokenType.LPAREN, "("),
            Token(TokenType.LPAREN, "("),
            Token(TokenType.NUMBER, 2.0),
            Token(TokenType.OPERATOR, "+"),
            Token(TokenType.NUMBER, 3.0),
            Token(TokenType.RPAREN, ")"),
            Token(TokenType.OPERATOR, "*"),
            Token(TokenType.NUMBER, 4.0),
            Token(TokenType.RPAREN, ")"),
        ]
        assert tokens == expected


class TestInfixToPostfix:
    """
    Test cases for FR-1.6.2: Shunting Yard Algorithm (Infix to Postfix conversion)
    
    Tests cover:
    - Simple expressions with single operator
    - Operator precedence (multiplication/division before addition/subtraction)
    - Parentheses handling
    - Left-to-right associativity
    - Nested parentheses
    - Mixed operators with precedence
    - Error cases (mismatched parentheses)
    
    Minimum 12 test cases as per FR-1.6 requirements
    """
    
    # Implements FR-1.6.2: Shunting Yard - Simple Cases
    def test_simple_addition(self):
        """Test converting simple addition: '2 + 3' → '2 3 +'"""
        tokens = tokenize("2 + 3")
        postfix = infix_to_postfix(tokens)
        expected = [
            Token(TokenType.NUMBER, 2.0),
            Token(TokenType.NUMBER, 3.0),
            Token(TokenType.OPERATOR, "+"),
        ]
        assert postfix == expected
    
    def test_simple_subtraction(self):
        """Test converting simple subtraction: '5 - 3' → '5 3 -'"""
        tokens = tokenize("5 - 3")
        postfix = infix_to_postfix(tokens)
        expected = [
            Token(TokenType.NUMBER, 5.0),
            Token(TokenType.NUMBER, 3.0),
            Token(TokenType.OPERATOR, "-"),
        ]
        assert postfix == expected
    
    def test_simple_multiplication(self):
        """Test converting simple multiplication: '4 * 5' → '4 5 *'"""
        tokens = tokenize("4 * 5")
        postfix = infix_to_postfix(tokens)
        expected = [
            Token(TokenType.NUMBER, 4.0),
            Token(TokenType.NUMBER, 5.0),
            Token(TokenType.OPERATOR, "*"),
        ]
        assert postfix == expected
    
    def test_simple_division(self):
        """Test converting simple division: '10 / 2' → '10 2 /'"""
        tokens = tokenize("10 / 2")
        postfix = infix_to_postfix(tokens)
        expected = [
            Token(TokenType.NUMBER, 10.0),
            Token(TokenType.NUMBER, 2.0),
            Token(TokenType.OPERATOR, "/"),
        ]
        assert postfix == expected
    
    # Implements FR-1.6.2: Shunting Yard - Operator Precedence
    def test_precedence_mult_before_add(self):
        """Test precedence: '2 + 3 * 4' → '2 3 4 * +'"""
        tokens = tokenize("2 + 3 * 4")
        postfix = infix_to_postfix(tokens)
        expected = [
            Token(TokenType.NUMBER, 2.0),
            Token(TokenType.NUMBER, 3.0),
            Token(TokenType.NUMBER, 4.0),
            Token(TokenType.OPERATOR, "*"),
            Token(TokenType.OPERATOR, "+"),
        ]
        assert postfix == expected
    
    def test_precedence_div_before_sub(self):
        """Test precedence: '10 - 6 / 2' → '10 6 2 / -'"""
        tokens = tokenize("10 - 6 / 2")
        postfix = infix_to_postfix(tokens)
        expected = [
            Token(TokenType.NUMBER, 10.0),
            Token(TokenType.NUMBER, 6.0),
            Token(TokenType.NUMBER, 2.0),
            Token(TokenType.OPERATOR, "/"),
            Token(TokenType.OPERATOR, "-"),
        ]
        assert postfix == expected
    
    def test_left_to_right_same_precedence(self):
        """Test left-to-right for same precedence: '10 - 5 + 2' → '10 5 - 2 +'"""
        tokens = tokenize("10 - 5 + 2")
        postfix = infix_to_postfix(tokens)
        expected = [
            Token(TokenType.NUMBER, 10.0),
            Token(TokenType.NUMBER, 5.0),
            Token(TokenType.OPERATOR, "-"),
            Token(TokenType.NUMBER, 2.0),
            Token(TokenType.OPERATOR, "+"),
        ]
        assert postfix == expected
    
    # Implements FR-1.6.2: Shunting Yard - Parentheses
    def test_parentheses_override_precedence(self):
        """Test parentheses: '(2 + 3) * 4' → '2 3 + 4 *'"""
        tokens = tokenize("(2 + 3) * 4")
        postfix = infix_to_postfix(tokens)
        expected = [
            Token(TokenType.NUMBER, 2.0),
            Token(TokenType.NUMBER, 3.0),
            Token(TokenType.OPERATOR, "+"),
            Token(TokenType.NUMBER, 4.0),
            Token(TokenType.OPERATOR, "*"),
        ]
        assert postfix == expected
    
    def test_nested_parentheses(self):
        """Test nested parentheses: '((2 + 3) * 4) + 5' → '2 3 + 4 * 5 +'"""
        tokens = tokenize("((2 + 3) * 4) + 5")
        postfix = infix_to_postfix(tokens)
        expected = [
            Token(TokenType.NUMBER, 2.0),
            Token(TokenType.NUMBER, 3.0),
            Token(TokenType.OPERATOR, "+"),
            Token(TokenType.NUMBER, 4.0),
            Token(TokenType.OPERATOR, "*"),
            Token(TokenType.NUMBER, 5.0),
            Token(TokenType.OPERATOR, "+"),
        ]
        assert postfix == expected
    
    def test_complex_expression(self):
        """Test complex expression: '2 + 3 * 4 - 5 / 2'"""
        tokens = tokenize("2 + 3 * 4 - 5 / 2")
        postfix = infix_to_postfix(tokens)
        # Expected: 2 3 4 * + 5 2 / -
        expected = [
            Token(TokenType.NUMBER, 2.0),
            Token(TokenType.NUMBER, 3.0),
            Token(TokenType.NUMBER, 4.0),
            Token(TokenType.OPERATOR, "*"),
            Token(TokenType.OPERATOR, "+"),
            Token(TokenType.NUMBER, 5.0),
            Token(TokenType.NUMBER, 2.0),
            Token(TokenType.OPERATOR, "/"),
            Token(TokenType.OPERATOR, "-"),
        ]
        assert postfix == expected
    
    # Implements FR-1.6.2: Shunting Yard - Error Cases
    def test_mismatched_parentheses_extra_left(self):
        """Test error: mismatched parentheses '(2 + 3'"""
        tokens = tokenize("(2 + 3")
        # Manually create token list since tokenize doesn't validate parentheses
        tokens = [
            Token(TokenType.LPAREN, "("),
            Token(TokenType.NUMBER, 2.0),
            Token(TokenType.OPERATOR, "+"),
            Token(TokenType.NUMBER, 3.0),
        ]
        with pytest.raises(ValueError, match="Mismatched parentheses"):
            infix_to_postfix(tokens)
    
    def test_mismatched_parentheses_extra_right(self):
        """Test error: mismatched parentheses '2 + 3)'"""
        tokens = [
            Token(TokenType.NUMBER, 2.0),
            Token(TokenType.OPERATOR, "+"),
            Token(TokenType.NUMBER, 3.0),
            Token(TokenType.RPAREN, ")"),
        ]
        with pytest.raises(ValueError, match="Mismatched parentheses"):
            infix_to_postfix(tokens)
    
    def test_multiple_operators_with_parens(self):
        """Test: '(10 - 2) * (5 + 3)' → '10 2 - 5 3 + *'"""
        tokens = tokenize("(10 - 2) * (5 + 3)")
        postfix = infix_to_postfix(tokens)
        expected = [
            Token(TokenType.NUMBER, 10.0),
            Token(TokenType.NUMBER, 2.0),
            Token(TokenType.OPERATOR, "-"),
            Token(TokenType.NUMBER, 5.0),
            Token(TokenType.NUMBER, 3.0),
            Token(TokenType.OPERATOR, "+"),
            Token(TokenType.OPERATOR, "*"),
        ]
        assert postfix == expected


class TestEvaluatePostfix:
    """
    Test cases for FR-1.6.3: Postfix (RPN) Evaluation
    
    Tests cover:
    - All four operators (+, -, *, /)
    - Division by zero error handling
    - Negative numbers
    - Multiple operations
    - Complex expressions
    
    Minimum 10 test cases as per FR-1.6 requirements
    """
    
    # Implements FR-1.6.3: RPN Evaluator - Basic Operations
    def test_evaluate_simple_addition(self):
        """Test evaluating: '2 3 +' → 5"""
        postfix = [
            Token(TokenType.NUMBER, 2.0),
            Token(TokenType.NUMBER, 3.0),
            Token(TokenType.OPERATOR, "+"),
        ]
        result = evaluate_postfix(postfix)
        assert result == 5.0
    
    def test_evaluate_simple_subtraction(self):
        """Test evaluating: '5 3 -' → 2"""
        postfix = [
            Token(TokenType.NUMBER, 5.0),
            Token(TokenType.NUMBER, 3.0),
            Token(TokenType.OPERATOR, "-"),
        ]
        result = evaluate_postfix(postfix)
        assert result == 2.0
    
    def test_evaluate_simple_multiplication(self):
        """Test evaluating: '4 5 *' → 20"""
        postfix = [
            Token(TokenType.NUMBER, 4.0),
            Token(TokenType.NUMBER, 5.0),
            Token(TokenType.OPERATOR, "*"),
        ]
        result = evaluate_postfix(postfix)
        assert result == 20.0
    
    def test_evaluate_simple_division(self):
        """Test evaluating: '10 2 /' → 5"""
        postfix = [
            Token(TokenType.NUMBER, 10.0),
            Token(TokenType.NUMBER, 2.0),
            Token(TokenType.OPERATOR, "/"),
        ]
        result = evaluate_postfix(postfix)
        assert result == 5.0
    
    # Implements FR-1.6.3: RPN Evaluator - Complex Expressions
    def test_evaluate_precedence_expression(self):
        """Test evaluating: '2 3 4 * +' (2 + 3 * 4) → 14"""
        postfix = [
            Token(TokenType.NUMBER, 2.0),
            Token(TokenType.NUMBER, 3.0),
            Token(TokenType.NUMBER, 4.0),
            Token(TokenType.OPERATOR, "*"),
            Token(TokenType.OPERATOR, "+"),
        ]
        result = evaluate_postfix(postfix)
        assert result == 14.0
    
    def test_evaluate_with_parentheses(self):
        """Test evaluating: '2 3 + 4 *' ((2 + 3) * 4) → 20"""
        postfix = [
            Token(TokenType.NUMBER, 2.0),
            Token(TokenType.NUMBER, 3.0),
            Token(TokenType.OPERATOR, "+"),
            Token(TokenType.NUMBER, 4.0),
            Token(TokenType.OPERATOR, "*"),
        ]
        result = evaluate_postfix(postfix)
        assert result == 20.0
    
    def test_evaluate_negative_numbers(self):
        """Test evaluating with negative numbers: '-5 3 +' → -2"""
        postfix = [
            Token(TokenType.NUMBER, -5.0),
            Token(TokenType.NUMBER, 3.0),
            Token(TokenType.OPERATOR, "+"),
        ]
        result = evaluate_postfix(postfix)
        assert result == -2.0
    
    def test_evaluate_complex_expression(self):
        """Test evaluating: '2 3 4 * + 5 2 / -' (2 + 3 * 4 - 5 / 2) → 11.5"""
        postfix = [
            Token(TokenType.NUMBER, 2.0),
            Token(TokenType.NUMBER, 3.0),
            Token(TokenType.NUMBER, 4.0),
            Token(TokenType.OPERATOR, "*"),
            Token(TokenType.OPERATOR, "+"),
            Token(TokenType.NUMBER, 5.0),
            Token(TokenType.NUMBER, 2.0),
            Token(TokenType.OPERATOR, "/"),
            Token(TokenType.OPERATOR, "-"),
        ]
        result = evaluate_postfix(postfix)
        assert result == 11.5
    
    def test_evaluate_decimal_result(self):
        """Test evaluating with decimal result: '7 2 /' → 3.5"""
        postfix = [
            Token(TokenType.NUMBER, 7.0),
            Token(TokenType.NUMBER, 2.0),
            Token(TokenType.OPERATOR, "/"),
        ]
        result = evaluate_postfix(postfix)
        assert result == 3.5
    
    # Implements FR-1.6.3: RPN Evaluator - Error Cases
    def test_division_by_zero(self):
        """Test that division by zero raises ZeroDivisionError"""
        postfix = [
            Token(TokenType.NUMBER, 5.0),
            Token(TokenType.NUMBER, 0.0),
            Token(TokenType.OPERATOR, "/"),
        ]
        with pytest.raises(ZeroDivisionError, match="Division by zero"):
            evaluate_postfix(postfix)
    
    def test_evaluate_multiple_operations(self):
        """Test: '10 2 - 5 3 + *' ((10 - 2) * (5 + 3)) → 64"""
        postfix = [
            Token(TokenType.NUMBER, 10.0),
            Token(TokenType.NUMBER, 2.0),
            Token(TokenType.OPERATOR, "-"),
            Token(TokenType.NUMBER, 5.0),
            Token(TokenType.NUMBER, 3.0),
            Token(TokenType.OPERATOR, "+"),
            Token(TokenType.OPERATOR, "*"),
        ]
        result = evaluate_postfix(postfix)
        assert result == 64.0


class TestMultiplication:
    """
    Test cases for FR-1.3: Multiplication
    
    Tests cover all requirements from REQUIREMENTS.md FR-1.3:
    - Basic multiplication
    - Floating-point multiplication
    - Multiplication by zero
    - Negative number multiplication
    - Integration with other operators (via FR-1.5 precedence)
    """
    
    # Implements FR-1.3: Basic multiplication examples
    def test_simple_multiplication(self):
        """Test: '5 * 6' → 30"""
        result = parse("5 * 6")
        assert result == 30
    
    def test_multiplication_example_2(self):
        """Test: '3 * 4' → 12"""
        result = parse("3 * 4")
        assert result == 12
    
    def test_floating_point_multiplication(self):
        """Test: '2.5 * 4' → 10.0"""
        result = parse("2.5 * 4")
        assert result == 10.0
    
    # Implements FR-1.3: Edge cases
    def test_multiplication_by_zero(self):
        """Test: '5 * 0' → 0"""
        result = parse("5 * 0")
        assert result == 0
    
    def test_negative_multiplication(self):
        """Test: '-3 * 4' → -12"""
        result = parse("-3 * 4")
        assert result == -12
    
    def test_multiplication_two_negatives(self):
        """Test: '-3 * -4' → 12"""
        result = parse("-3 * -4")
        assert result == 12
    
    # Additional multiplication tests
    def test_multiplication_with_spaces(self):
        """Test multiplication with extra spaces"""
        result = parse("  7   *   8  ")
        assert result == 56
    
    def test_multiple_multiplications(self):
        """Test chained multiplication: '2 * 3 * 4' → 24"""
        result = parse("2 * 3 * 4")
        assert result == 24
    
    def test_multiplication_large_numbers(self):
        """Test multiplication with large numbers"""
        result = parse("123 * 456")
        assert result == 56088
    
    def test_multiplication_decimals(self):
        """Test multiplication with decimal numbers"""
        result = parse("1.5 * 2.5")
        assert result == 3.75
    
    # Implements FR-1.5: Operator precedence with multiplication
    def test_multiplication_precedence_over_addition(self):
        """Test: '2 + 3 * 4' → 14 (not 20)"""
        result = parse("2 + 3 * 4")
        assert result == 14
    
    def test_multiplication_precedence_over_subtraction(self):
        """Test: '10 - 2 * 3' → 4 (not 24)"""
        result = parse("10 - 2 * 3")
        assert result == 4
    
    def test_mixed_operations_with_multiplication(self):
        """Test: '5 * 2 + 3' → 13"""
        result = parse("5 * 2 + 3")
        assert result == 13
