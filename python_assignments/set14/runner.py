import demo
print("Runner finished")

# When we run `demo.py` directly, Python treats it as the main program. Therefore, the value of `__name__` is set to `"__main__"`.

# However, when we run `runner.py`, it imports `demo.py`. In this case, `demo.py` is being used as a module rather than being run directly, so its `__name__` becomes `"demo"`. The code inside `demo.py` still executes during the import, and then `runner.py` continues executing and prints `"Runner finished"`.

# So, the main difference is:

# * Running a file directly → `__name__` is `"__main__"`
# * Importing a file as a module → `__name__` is the module's name
