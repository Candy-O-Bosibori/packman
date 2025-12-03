from torch import tensor
# from eightpuzzle import *


def eight_puzzle_heuristic(state, search_space):
    goal = tensor([[1,2,3],
                            [4,5,6],
                            [7,8,0]])
    diff = state != goal
    return int(diff.sum())
    

def food_heuristic(state, search_space):
    position, food_positions = state  # food_positions is a frozenset
    
    # If no more food, heuristic is 0
    if not food_positions:
        return 0
    
    px, py = position
    max_dist = 0
    
    # food_positions is already an iterable of (r, c)
    for fx, fy in food_positions:
        dist = abs(px - fx) + abs(py - fy)
        if dist > max_dist:
            max_dist = dist
    
    return max_dist


if __name__ == "__main__":
    space = EightPuzzleSearchSpace(example_eight_puzzles[12])
    print(eight_puzzle_heuristic(example_eight_puzzles[2], space))
