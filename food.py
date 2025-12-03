from search import SearchSpace

class PacmanFoodSearchSpace(SearchSpace):

    DIRECTIONS = {
        "North": (0, 1),
        "South": (0, -1),
        "East":  (1, 0),
        "West":  (-1, 0),
    }
    def __init__(self, state):
        self.height = state["height"]
        self.width = state["width"]
        self.walls = set(state["walls"])
        self.start = state["pacman"]
        self.food = set(state["food"])

    def get_start_state(self):
        return (self.start, frozenset(self.food))

    def is_final_state(self, state):
        pos, remaining_food = state
        return len(remaining_food) == 0
        

    def get_successors(self, state):
        successors = []
        (x, y), remaining_food = state

        for direction, (dx, dy) in self.DIRECTIONS.items():
            nx, ny = x + dx, y + dy
            if (nx, ny) in self.walls:
                continue

            # remove food if eaten
            new_food = remaining_food - {(nx, ny)} if (nx, ny) in remaining_food else remaining_food

            next_state = ((nx, ny), frozenset(new_food))
            successors.append((next_state, direction, 1))

        return successors
    

if __name__ == "__main__":
    maze = {
        "height": 4,
        "width": 5,
        "walls": {(0,0), (0,1), (0,2), (0,3), (1,0), (1,3), (2,0), (2,2), (2,3), 
                  (3,0), (3,3), (4,0), (4,1), (4,2), (4,3)},
        "food": {(1,12), (2,1), (3,2)},
        "pacman": (3,1),
    }

    space = PacmanFoodSearchSpace(maze)
    start = space.get_start_state()
    
    # print(start)
    print(space.is_final_state(start))
    print(space.get_successors(start))