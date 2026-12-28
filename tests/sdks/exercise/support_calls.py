from unifi_unofficial_sdk.core import Upload

UPLOAD = Upload(b"file data", 'a "b".png', "image/png")


def same(value):
    return value


def first(stream):
    with stream:
        return next(iter(stream))
