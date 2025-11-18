"""
Command Line Interface for Mathematical Formula Parser.

This module implements FR-5: Command Line Interface
Provides both interactive (REPL) and single expression evaluation modes.
Implements NFR-6.7: Logging configuration via CLI flags
"""

import argparse
import logging
import sys
from src import __version__
from src.parser import parse

# Module-level variable to track debug state in interactive mode
_debug_mode = False


def evaluate_expression(expression: str) -> str:
    """
    Evaluate a mathematical expression and return result as string.

    Implements FR-5.1 and FR-5.2: Expression evaluation with error handling

    Args:
        expression (str): Mathematical expression to evaluate

    Returns:
        str: Result as string, or error message if evaluation fails

    Examples:
        >>> evaluate_expression("2 + 3")
        '5'
        >>> "Error:" in evaluate_expression("abc")
        True
    """
    if not expression or not expression.strip():
        return "Error: Empty expression"

    try:
        result = parse(expression)
        return str(result)
    except ValueError as e:
        return f"Error: {e}"
    except Exception as e:
        return f"Error: {e}"


def show_help() -> None:
    """
    Display help information in interactive mode.

    Implements FR-5.3: Help information
    """
    help_text = """
Available Commands:
  help          - Show this help message
  exit, quit    - Exit the calculator
  
Supported Operations:
  +             - Addition       (e.g., 2 + 3)
  -             - Subtraction    (e.g., 10 - 4)
  
Examples:
  calc> 2 + 3
  Result: 5
  
  calc> 10 - 4
  Result: 6
  
  calc> 5 + 3 - 2
  Result: 6
"""
    print(help_text)


def run_interactive() -> None:
    """
    Run interactive REPL mode.

    Implements FR-5.1: Interactive Mode
    Implements NFR-6.7: REPL commands for debug control
    Displays prompt, accepts input, evaluates expressions, and handles special commands.
    """
    global _debug_mode  # pylint: disable=global-statement

    print(f"Mathematical Formula Parser v{__version__}")
    print("Type 'help' for instructions, 'exit' to quit.\n")

    while True:
        try:
            user_input = input("calc> ").strip()

            # Handle empty input
            if not user_input:
                continue

            # Handle special commands
            if user_input.lower() in ("exit", "quit"):
                print("Goodbye!")
                break

            if user_input.lower() == "help":
                show_help()
                continue

            # Implements NFR-6.7: debug on/off commands
            if user_input.lower() == "debug on":
                _debug_mode = True
                logging.getLogger("src.parser").setLevel(logging.DEBUG)
                logging.basicConfig(level=logging.DEBUG, force=True)
                print("Debug mode enabled")
                continue

            if user_input.lower() == "debug off":
                _debug_mode = False
                logging.getLogger("src.parser").setLevel(logging.INFO)
                print("Debug mode disabled")
                continue

            # Implements NFR-6.7: trace <expression> command
            if user_input.lower().startswith("trace "):
                expression = user_input[6:]  # Remove "trace " prefix
                # Temporarily enable debug mode
                old_level = logging.getLogger("src.parser").getEffectiveLevel()
                logging.getLogger("src.parser").setLevel(logging.DEBUG)
                logging.basicConfig(level=logging.DEBUG, force=True)

                result = evaluate_expression(expression)
                if result.startswith("Error:"):
                    print(result)
                else:
                    print(f"Result: {result}")

                # Restore previous log level
                logging.getLogger("src.parser").setLevel(old_level)
                continue

            # Evaluate expression
            result = evaluate_expression(user_input)
            if result.startswith("Error:"):
                print(result)
            else:
                print(f"Result: {result}")

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break

        except EOFError:
            print("\nGoodbye!")
            break


def main() -> int:
    """
    Main entry point for CLI.

    Implements FR-5.2 and FR-5.3: Argument parsing and mode selection
    Implements NFR-6.7: CLI flags for logging configuration

    Returns:
        int: Exit code (0 for success, 1 for error)
    """
    parser = argparse.ArgumentParser(
        prog="Mathematical Formula Parser",
        description="Parse and evaluate mathematical expressions",
        epilog="Examples: '2 + 3', '10 - 4', '5 + 3 - 2'",
    )

    parser.add_argument(
        "expression",
        nargs="?",
        help="Mathematical expression to evaluate (if not provided, enters interactive mode)",
    )

    parser.add_argument(
        "-v",
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )

    # Implements NFR-6.7: --debug flag
    parser.add_argument(
        "--debug",
        action="store_true",
        help="Enable DEBUG level logging (shows detailed trace)",
    )

    # Implements NFR-6.7: --trace flag (alias for --debug)
    parser.add_argument(
        "--trace",
        action="store_true",
        help="Enable trace mode (alias for --debug)",
    )

    # Implements NFR-6.7: --log-file flag
    parser.add_argument(
        "--log-file",
        type=str,
        metavar="PATH",
        help="Write logs to specified file",
    )

    args = parser.parse_args()

    # Configure logging based on flags
    log_level = logging.INFO
    if args.debug or args.trace:
        log_level = logging.DEBUG

    # Configure logging handlers
    handlers = []

    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(log_level)
    console_formatter = logging.Formatter("%(levelname)s - %(message)s")
    console_handler.setFormatter(console_formatter)
    handlers.append(console_handler)

    # File handler if --log-file specified
    if args.log_file:
        file_handler = logging.FileHandler(args.log_file, mode="w")
        file_handler.setLevel(log_level)
        file_formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )
        file_handler.setFormatter(file_formatter)
        handlers.append(file_handler)

    # Configure root logger and parser logger
    logging.basicConfig(level=log_level, handlers=handlers, force=True)

    # Set level for parser logger specifically
    parser_logger = logging.getLogger("src.parser")
    parser_logger.setLevel(log_level)

    # Single expression mode
    if args.expression is not None:
        result = evaluate_expression(args.expression)
        print(result)
        return 1 if result.startswith("Error:") else 0

    # Interactive mode
    run_interactive()
    return 0


if __name__ == "__main__":
    sys.exit(main())
