import sys


def debug(fmt, *args, **kwargs):
    kwargs['file'] = sys.stderr
    print(fmt, *args, **kwargs)
