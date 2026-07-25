def get(path):

    def register(func):
        print(f"Registering route: {path}")
        print(f"Function Name: {func.__name__}")
        return func

    return register


@get("/")
def home():
    print("Home Function")