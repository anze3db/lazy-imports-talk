from cyclic_b import function_b


def function_a(depth=0):

    if depth > 0:
        return "A"
    return "A calls " + function_b(depth + 1)


if __name__ == "__main__":
    print("cyclic_a:", function_a())
