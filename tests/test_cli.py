"""
Test suite for Command Line Interface (CLI).

This module contains tests for FR-5: Command Line Interface
organized by functional requirements from REQUIREMENTS.md.
"""

import logging
import sys
from io import StringIO
from unittest.mock import patch
import pytest
from src.cli import main, run_interactive, evaluate_expression


class TestSingleExpressionMode:
    """
    Test cases for FR-5.2: Single Expression Mode

    Tests cover:
    - Valid expression evaluation
    - Error handling
    - Exit codes
    """

    # Implements FR-5.2: Single Expression Mode - Happy Path
    def test_single_expression_addition(self, capsys):
        """Test single expression: 2 + 3 = 5"""
        with patch.object(sys, "argv", ["cli.py", "2 + 3"]):
            exit_code = main()
        captured = capsys.readouterr()
        assert "5" in captured.out
        assert exit_code == 0

    def test_single_expression_subtraction(self, capsys):
        """Test single expression: 10 - 4 = 6"""
        with patch.object(sys, "argv", ["cli.py", "10 - 4"]):
            exit_code = main()
        captured = capsys.readouterr()
        assert "6" in captured.out
        assert exit_code == 0

    def test_single_expression_mixed(self, capsys):
        """Test single expression: 5 + 3 - 2 = 6"""
        with patch.object(sys, "argv", ["cli.py", "5 + 3 - 2"]):
            exit_code = main()
        captured = capsys.readouterr()
        assert "6" in captured.out
        assert exit_code == 0

    def test_single_expression_float(self, capsys):
        """Test single expression with float: 10.5 - 2.3"""
        with patch.object(sys, "argv", ["cli.py", "10.5 - 2.3"]):
            exit_code = main()
        captured = capsys.readouterr()
        assert "8.2" in captured.out
        assert exit_code == 0

    # Implements FR-5.2: Error Handling
    def test_single_expression_invalid(self, capsys):
        """Test invalid expression shows error"""
        with patch.object(sys, "argv", ["cli.py", "abc"]):
            exit_code = main()
        captured = capsys.readouterr()
        assert "Error:" in captured.out
        assert exit_code == 1

    def test_single_expression_empty(self, capsys):
        """Test empty expression shows error"""
        with patch.object(sys, "argv", ["cli.py", ""]):
            exit_code = main()
        captured = capsys.readouterr()
        assert "Error:" in captured.out
        assert exit_code == 1


class TestHelpAndVersion:
    """
    Test cases for FR-5.3: Help and Version Information

    Tests cover:
    - Help display
    - Version display
    """

    # Implements FR-5.3: Help Information
    def test_help_flag(self, capsys):
        """Test --help flag displays help"""
        with patch.object(sys, "argv", ["cli.py", "--help"]):
            with pytest.raises(SystemExit) as exc_info:
                main()
        assert exc_info.value.code == 0
        captured = capsys.readouterr()
        assert "usage:" in captured.out.lower() or "help" in captured.out.lower()

    def test_help_flag_short(self, capsys):
        """Test -h flag displays help"""
        with patch.object(sys, "argv", ["cli.py", "-h"]):
            with pytest.raises(SystemExit) as exc_info:
                main()
        assert exc_info.value.code == 0
        captured = capsys.readouterr()
        assert "usage:" in captured.out.lower() or "help" in captured.out.lower()

    # Implements FR-5.3: Version Information
    def test_version_flag(self, capsys):
        """Test --version flag displays version"""
        with patch.object(sys, "argv", ["cli.py", "--version"]):
            with pytest.raises(SystemExit) as exc_info:
                main()
        assert exc_info.value.code == 0
        captured = capsys.readouterr()
        assert "1.0.0" in captured.out

    def test_version_flag_short(self, capsys):
        """Test -v flag displays version"""
        with patch.object(sys, "argv", ["cli.py", "-v"]):
            with pytest.raises(SystemExit) as exc_info:
                main()
        assert exc_info.value.code == 0
        captured = capsys.readouterr()
        assert "1.0.0" in captured.out


class TestInteractiveMode:
    """
    Test cases for FR-5.1: Interactive Mode (REPL)

    Tests cover:
    - Expression evaluation
    - Special commands (exit, quit, help)
    - Error handling
    """

    # Implements FR-5.1: Interactive Mode - Happy Path
    def test_interactive_single_expression(self):
        """Test interactive mode with single expression"""
        with patch("builtins.input", side_effect=["2 + 3", "exit"]):
            with patch("sys.stdout", new=StringIO()) as fake_out:
                run_interactive()
                output = fake_out.getvalue()
                assert "5" in output

    def test_interactive_multiple_expressions(self):
        """Test interactive mode with multiple expressions"""
        with patch("builtins.input", side_effect=["2 + 3", "10 - 4", "exit"]):
            with patch("sys.stdout", new=StringIO()) as fake_out:
                run_interactive()
                output = fake_out.getvalue()
                assert "5" in output
                assert "6" in output

    def test_interactive_exit_command(self):
        """Test exit command"""
        with patch("builtins.input", side_effect=["exit"]):
            with patch("sys.stdout", new=StringIO()) as fake_out:
                run_interactive()
                output = fake_out.getvalue()
                assert "Goodbye" in output or "goodbye" in output

    def test_interactive_quit_command(self):
        """Test quit command"""
        with patch("builtins.input", side_effect=["quit"]):
            with patch("sys.stdout", new=StringIO()) as fake_out:
                run_interactive()
                output = fake_out.getvalue()
                assert "Goodbye" in output or "goodbye" in output

    def test_interactive_help_command(self):
        """Test help command in interactive mode"""
        with patch("builtins.input", side_effect=["help", "exit"]):
            with patch("sys.stdout", new=StringIO()) as fake_out:
                run_interactive()
                output = fake_out.getvalue()
                assert "help" in output.lower() or "usage" in output.lower()

    # Implements FR-5.1: Error Handling
    def test_interactive_invalid_expression(self):
        """Test invalid expression handling in interactive mode"""
        with patch("builtins.input", side_effect=["abc", "exit"]):
            with patch("sys.stdout", new=StringIO()) as fake_out:
                run_interactive()
                output = fake_out.getvalue()
                assert "Error:" in output

    def test_interactive_empty_input(self):
        """Test empty input handling"""
        with patch("builtins.input", side_effect=["", "2 + 3", "exit"]):
            with patch("sys.stdout", new=StringIO()) as fake_out:
                run_interactive()
                output = fake_out.getvalue()
                # Should continue and process next input
                assert "5" in output

    def test_interactive_eof_handling(self):
        """Test EOF (Ctrl+D/Ctrl+Z) handling"""
        with patch("builtins.input", side_effect=EOFError):
            with patch("sys.stdout", new=StringIO()) as fake_out:
                run_interactive()
                output = fake_out.getvalue()
                # Should exit gracefully
                assert "Goodbye" in output or "goodbye" in output or output != ""

    def test_interactive_keyboard_interrupt(self):
        """Test Ctrl+C handling"""
        with patch("builtins.input", side_effect=KeyboardInterrupt):
            with patch("sys.stdout", new=StringIO()) as fake_out:
                run_interactive()
                output = fake_out.getvalue()
                # Should exit gracefully
                assert "Goodbye" in output or "goodbye" in output or output != ""


class TestEvaluateExpression:
    """
    Test cases for evaluate_expression helper function

    Tests the core evaluation logic used by CLI
    """

    def test_evaluate_valid_expression(self):
        """Test evaluating valid expression"""
        result = evaluate_expression("2 + 3")
        assert result == "5"

    def test_evaluate_float_result(self):
        """Test evaluating expression with float result"""
        result = evaluate_expression("10.5 - 2.3")
        assert "8.2" in result

    def test_evaluate_invalid_expression(self):
        """Test evaluating invalid expression returns error"""
        result = evaluate_expression("abc")
        assert "Error:" in result

    def test_evaluate_empty_expression(self):
        """Test evaluating empty expression returns error"""
        result = evaluate_expression("")
        assert "Error:" in result


class TestLoggingFlags:
    """
    Test cases for NFR-6.7: CLI Logging Configuration

    Tests cover:
    - --debug flag
    - --trace flag (alias for --debug)
    - --log-file flag
    - debug on/off commands in REPL
    """

    # Implements NFR-6.7: --debug flag
    def test_debug_flag_enables_debug_logging(self, capsys):
        """Test --debug flag enables DEBUG level logging"""
        with patch.object(sys, "argv", ["cli.py", "--debug", "2 + 3"]):
            main()

        # Check that DEBUG logs are present in output
        captured = capsys.readouterr()
        assert "DEBUG" in captured.out
        assert "Input expression:" in captured.out

    def test_trace_flag_enables_debug_logging(self, capsys):
        """Test --trace flag enables DEBUG level logging"""
        with patch.object(sys, "argv", ["cli.py", "--trace", "5 + 10"]):
            main()

        # Check that DEBUG logs are present in output
        captured = capsys.readouterr()
        assert "DEBUG" in captured.out
        assert "Input expression:" in captured.out

    def test_no_debug_flag_info_level(self, capsys, caplog):
        """Test that without --debug, INFO level is used"""
        with patch.object(sys, "argv", ["cli.py", "2 + 3"]):
            with caplog.at_level(logging.DEBUG):
                main()

        # Check that DEBUG logs are not printed to console
        # (they might be in caplog but not at INFO level)
        captured = capsys.readouterr()
        assert "DEBUG" not in captured.out

    def test_debug_flag_shows_trace_output(self, capsys):
        """Test that --debug shows detailed trace output"""
        with patch.object(sys, "argv", ["cli.py", "--debug", "2 + 3"]):
            main()

        captured = capsys.readouterr()
        # Should show debug information
        assert "Input expression:" in captured.out or "Tokenized:" in captured.out

    def test_log_file_flag(self, capsys, tmp_path):
        """Test --log-file flag creates log file"""
        log_file = tmp_path / "test.log"
        with patch.object(
            sys, "argv", ["cli.py", "--log-file", str(log_file), "2 + 3"]
        ):
            main()

        # Check that log file was created
        assert log_file.exists()

        # Check that log file contains log entries
        log_content = log_file.read_text()
        assert len(log_content) > 0

    def test_interactive_debug_on_command(self):
        """Test 'debug on' command in interactive mode"""
        with patch("builtins.input", side_effect=["debug on", "2 + 3", "exit"]):
            with patch("sys.stdout", new=StringIO()) as fake_out:
                run_interactive()
                output = fake_out.getvalue()
                # After 'debug on', should see debug output
                assert "debug" in output.lower() or "trace" in output.lower()

    def test_interactive_debug_off_command(self):
        """Test 'debug off' command in interactive mode"""
        with patch(
            "builtins.input", side_effect=["debug on", "debug off", "2 + 3", "exit"]
        ):
            with patch("sys.stdout", new=StringIO()) as fake_out:
                run_interactive()
                output = fake_out.getvalue()
                # Should acknowledge debug off
                assert "off" in output.lower() or "disabled" in output.lower()

    def test_interactive_trace_command(self):
        """Test 'trace <expression>' command in interactive mode"""
        with patch("builtins.input", side_effect=["trace 5 + 3", "exit"]):
            with patch("sys.stdout", new=StringIO()) as fake_out:
                run_interactive()
                output = fake_out.getvalue()
                # Should show trace output and result
                assert "8" in output
