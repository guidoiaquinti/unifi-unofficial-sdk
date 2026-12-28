from unifi_unofficial_sdk.core import Upload

UPLOAD = Upload(b"file data", 'a "b".png', "image/png")


def same(value):
    return value


def first(stream):
    if hasattr(stream, "__aiter__"):
        return first_async(stream)
    with stream:
        return next(iter(stream))


async def first_async(stream):
    async with stream:
        return await anext(aiter(stream))


def collect(items):
    return collect_async(items) if hasattr(items, "__aiter__") else list(items)


async def collect_async(items):
    return [item async for item in items]
