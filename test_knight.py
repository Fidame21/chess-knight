
from knight import knight_move, knights_collision


print("Проверка функции knight_move:")

print("Пример 1:", knight_move((1, 1), (2, 3)))
print("Пример 2:", knight_move((1, 1), (8, 8)))
print("Пример 3:", knight_move((4, 4), (4, 4)))
print("Пример 4:", knight_move((1, 1), (3, 3)))


print("\nПроверка функции knights_collision:")

print("Пример 1:", knights_collision((1, 1), (1, 1)))
print("Пример 2:", knights_collision((1, 1), (2, 3)))
print("Пример 3:", knights_collision((1, 1), (8, 8)))
