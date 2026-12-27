def test_func():
    with open('test.html', 'r') as file:
        content = file.read()
    print('content:', content)
test_func()