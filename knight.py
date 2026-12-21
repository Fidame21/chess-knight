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