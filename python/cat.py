# i = 0
# while i < 3:
#     print("Meow")
#     i += 1
# else:
#     print("Ran away!!!")

# for i in [0, 1 , 2]:
#     print("Meow")

# for _ in range(3):
#     print("Meow")

# m = 0
# while True:
#     print(f"Meow")
#     m += 1
#     if m > 5:
#         break
# print("Ran away!!!")

def main():
    meow(3)


def meow(n):
    for i in range(n):
        print("meow")


if __name__ == "__main__":
    main()