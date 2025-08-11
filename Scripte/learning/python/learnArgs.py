def test_keywords(**kwargs):
    print("kwargs")
    print(kwargs)


def test_more(*args, **kwargs):
    print("*args, **kwargs")
    print(args)
    print(kwargs)


def test_more2(args, **kwargs):
    print("*args, **kwargs 2")
    print(args)
    print(kwargs)


if __name__ == '__main__':
    test_keywords(hallo='wert1', param=23)
    test_more(42, hallo='wert2', param=23)
    test_more2(42, hallo='wert3', param=23)
