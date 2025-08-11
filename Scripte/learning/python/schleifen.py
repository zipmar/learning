y = 0


def ausgabe():
    print("World")


while y < 3:
    ausgabe()
    y += 1

print('____________________________________')

for x in range(5):
    ausgabe()
    print(x)

print('____________________________________')

for x in range(0, 10, 5):
    ausgabe()
    print(x)

if __name__ == '__main__':
    ausgabe()
