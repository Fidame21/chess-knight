
from typing import Tuple
from collections import deque


def knight_move(start: Tuple[int, int], finish: Tuple[int, int]) -> int:
    """
    Вычисляет минимальное количество ходов коня
    между двумя клетками шахматной доски.
    """

    moves = [
        (2, 1), (2, -1),
        (-2, 1), (-2, -1),
        (1, 2), (1, -2),
        (-1, 2), (-1, -2)
    ]

    queue = deque([(start, 0)])
    visited = {start}

    while queue:
        position, distance = queue.popleft()

        if position == finish:
            return distance

        x, y = position

        for dx, dy in moves:
            new_x = x + dx
            new_y = y + dy

            if 1 <= new_x <= 8 and 1 <= new_y <= 8:
                new_position = (new_x, new_y)

                if new_position not in visited:
                    visited.add(new_position)
                    queue.append((new_position, distance + 1))

    return -1


def knights_collision(first: Tuple[int, int], second: Tuple[int, int]) -> int:
    """
    Вычисляет минимальное количество ходов,
    за которое два коня могут оказаться на одной клетке
    после одинакового количества ходов.
    """

    first_distances = {}
    second_distances = {}

    for x in range(1, 9):
        for y in range(1, 9):
            position = (x, y)

            first_distances[position] = knight_move(first, position)
            second_distances[position] = knight_move(second, position)

    common_distances = []

    for position in first_distances:
        first_distance = first_distances[position]
        second_distance = second_distances[position]

        if first_distance == second_distance:
            common_distances.append(first_distance)

    if common_distances:
        return min(common_distances)

    return -1
