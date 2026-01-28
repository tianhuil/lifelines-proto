"""Main entry point for the lifelines-proto application."""


def greet(name: str) -> str:
    """
    Generate a greeting message for the given name.

    Args:
        name: The name to greet.

    Returns:
        A greeting message.
    """
    return f"Hello, {name}!"


def main() -> None:
    """Run the application."""
    message = greet("World")
    print(message)


if __name__ == "__main__":
    main()
