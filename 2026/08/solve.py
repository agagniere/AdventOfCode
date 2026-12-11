from functools import cache


# Returns the index and value of
# the smallest triangular number strictly superior to n
def triangular_ceiling(n: int) -> (int, int):
    index = 0
    value = 0
    while(value <= n):
        index += 1
        value += index
    return index, value

seed = input().split(': ')[1]

@cache # Saves half a second
def charAt(index: int):
    if index < len(seed):
        return seed[index]
    index -= len(seed)
    triangular_index, triangular_value = triangular_ceiling(index)
    distance_to_ceiling = triangular_value - index - 1
    equivalent_index = distance_to_ceiling + triangular_index - 1
    return charAt(equivalent_index)

def password(start, length):
    return ''.join(charAt(i - 1) for i in range(start, start + length))

start = int(input().split(': ')[1])
length = int(input().split(': ')[1])

print(password(start, length))
print(password(start + 100000000000000, length))
