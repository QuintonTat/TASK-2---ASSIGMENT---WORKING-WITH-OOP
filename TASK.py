import random
from collections import deque


class Rat:
    """Represent the rat in the game."""

    def __init__(self, room: int):
        """Initialize the rat in a starting room."""
        self.starting = room
        self.current = room
        self.alive = True
        self.moves_left = 10


class Cheese:
    """Represent the cheese location."""

    def __init__(self, room: int):
        """Initialize the cheese in a room."""
        self.room = room


class Cat:
    """Represent the cat location."""

    def __init__(self, room: int):
        """Initialize the cat in a room."""
        self.room = room


class Map:
    """Represent the room map and valid connections."""

    ADJACENCY = {
        1: [2, 3],
        2: [1, 4],
        3: [1, 4, 6],
        4: [2, 3, 7],
        5: [6],
        6: [3, 5, 7, 9],
        7: [4, 6, 8, 10],
        8: [7],
        9: [6, 10],
        10: [7, 9, 11],
        11: [10, 12, 13],
        12: [11, 14],
        13: [11, 14],
        14: [12, 13],
    }

    def __init__(self):
        """Store all room ids."""
        self.rooms = list(self.ADJACENCY.keys())

    def random_room(self) -> int:
        """Return a random room from the map."""
        return random.choice(self.rooms)

    def valid_move(self, current_room: int, next_room: int) -> bool:
        """Check whether a move between two rooms is allowed."""
        return next_room in self.ADJACENCY.get(current_room, [])

    def shortest_distance(self, start: int, goal: int):
        """Return the shortest number of moves between two rooms."""
        if start == goal:
            return 0

        queue = deque([(start, 0)])
        visited = {start}

        while queue:
            room, dist = queue.popleft()

            for neighbor in self.ADJACENCY[room]:
                if neighbor == goal:
                    return dist + 1
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, dist + 1))

        return None


def create_game():
    """Create a new game with random positions for rat, cheese, and cat."""
    game_map = Map()

    rat_room = game_map.random_room()
    cheese_room = game_map.random_room()
    while cheese_room == rat_room:
        cheese_room = game_map.random_room()

    cat_room = game_map.random_room()
    while cat_room in (rat_room, cheese_room):
        cat_room = game_map.random_room()

    rat = Rat(rat_room)
    cheese = Cheese(cheese_room)
    cat = Cat(cat_room)

    return game_map, rat, cheese, cat


def cheese_hint(distance):
    """Return a message showing exact moves away from the cheese."""
    if distance == 0:
        return "The cheese is here!"
    return f"The cheese is {distance} move(s) away."


def cat_nearby(game_map, rat_room, cat_room):
    """Check whether the cat is in a neighbouring room."""
    return cat_room in game_map.ADJACENCY.get(rat_room, [])


def play_turn(game_map, rat, cheese, cat, next_room):
    """Process one player move and return the result message."""
    if not rat.alive:
        return "The rat is already dead."

    if rat.moves_left <= 0:
        rat.alive = False
        return "The cat got the rat."

    if not game_map.valid_move(rat.current, next_room):
        return f"Invalid move from {rat.current} to {next_room}."

    rat.current = next_room
    rat.moves_left -= 1

    if rat.current == cheese.room:
        rat.alive = False
        return "The rat found the cheese and wins!"

    if rat.current == cat.room:
        rat.alive = False
        return "The rat moved into the cat and lost."

    if rat.moves_left == 0:
        rat.alive = False
        return "The cat caught the rat after 10 moves."

    return f"Rat moved to {rat.current}. Moves left: {rat.moves_left}"


if __name__ == "__main__":
    game_map, rat, cheese, cat = create_game()

    print("Rat game started!")
    print(f"Rat starts in room {rat.current}")
    print("The cheese and cat are hidden.")

    while rat.alive:
        distance = game_map.shortest_distance(rat.current, cheese.room)

        print(f"\nCurrent room: {rat.current}")
        print(cheese_hint(distance))
        print(f"Adjacent rooms: {game_map.ADJACENCY[rat.current]}")

        if cat_nearby(game_map, rat.current, cat.room):
            print("Warning: the cat is in a neighbouring room!")

        try:
            move = int(input("Choose next room: "))
        except ValueError:
            print("Please enter a valid room number.")
            continue

        result = play_turn(game_map, rat, cheese, cat, move)
        print(result)

        if "wins" in result or "lost" in result or "caught" in result:
            break
