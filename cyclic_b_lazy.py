from cyclic_a_lazy import function_a


def function_b(depth=0):
    if depth > 0:
        return "B"
    return "B calls " + function_a(depth + 1)


if __name__ == "__main__":
    print("cyclic_b_lazy:", function_b())
