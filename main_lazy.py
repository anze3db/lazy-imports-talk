import argparse

lazy from slow_import import SlowClass, hello


def main() -> SlowClass:

    hello()
    return SlowClass()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Lazy imports talk demo")
    parser.parse_args()
    main()
