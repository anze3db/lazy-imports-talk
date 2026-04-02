print("slow_import: Preparing hello(), this will take a while")
import time

time.sleep(3)

print("slow_import: Done!")


def hello():
    print("slow_import: Olá")


class SlowClass:
    pass
