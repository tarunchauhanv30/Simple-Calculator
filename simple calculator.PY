print("This is a simple calculator program")
precedence = {
    '+': 1,
    '-': 1,
    '*': 2,
    '/': 2,
    '^': 3,
    '%': 3
}
def calculate(expression):
    items = []
    num = ""

    for ch in expression:
        if ch.isdigit() or ch == '.':
            num += ch
        else:
            items.append(float(num))
            items.append(ch)
            num = ""
    items.append(float(num))

    i = len(items) - 1
    while i >= 0:
        if items[i] == '^':
            items[i-1] = items[i-1] ** items[i+1]
            items.pop(i)
            items.pop(i)
        i -= 1
    i = 0
    while i < len(items):
        if items[i] == '*':
            items[i-1] = items[i-1] * items[i+1]
            items.pop(i)
            items.pop(i)
        elif items[i] == '/':
            if items[i+1] == 0:
                return "Can't Divide by Zero"
            items[i-1] = items[i-1] / items[i+1]
            items.pop(i)
            items.pop(i)
        elif items[i] == '%':
            items[i-1] = items[i-1] % items[i+1]
            items.pop(i)
            items.pop(i)
        else:
            i += 1
    result = items[0]
    i = 1
    while i < len(items):
        if items[i] == '+':
            result += items[i+1]
        elif items[i] == '-':
            result -= items[i+1]
        i += 2

    return result    