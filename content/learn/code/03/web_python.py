import asyncio

routes = {}


def get(path):
    def remember(function):
        routes[path] = function
        return function

    return remember


@get("/")
async def home() -> str:
    await asyncio.sleep(0.1)
    return "Welcome"


async def main():
    print(await routes["/"]())


asyncio.run(main())
