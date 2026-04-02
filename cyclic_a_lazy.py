lazy from cyclic_b_lazy import function_b


def function_a(depth=0):
    if depth > 0:
        return "A"
    return "A calls " + function_b(depth + 1)


if __name__ == "__main__":
    print(function_a())
