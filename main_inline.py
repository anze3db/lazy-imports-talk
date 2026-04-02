import argparse
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from slow_import import SlowClass


def main() -> SlowClass:
    from slow_import import SlowClass, hello

    print("main_inline: Running main()")
    hello()
    return SlowClass()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Lazy imports talk demo")
    parser.parse_args()
    main()
