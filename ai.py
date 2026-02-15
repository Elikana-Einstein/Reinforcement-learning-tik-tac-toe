import random
import copy
Q = {}
ALPHA = 0.1

def train():
    class episode:
        def __init__(self):
            self.state = []
            self.reward = 0


    def check_win(board,player):
        # Vertical
        for col in range(3):
            if all(board[row][col] == player for row in range(3)):
                return True
        # Horizontal
        for row in range(3):
            if all(board[row][col] == player for col in range(3)):
                return True
        # Diagonals
        if all(board[i][i] == player for i in range(3)):
            return True
        if all(board[i][2 - i] == player for i in range(3)):
            return True
        return False
    def is_board_full(board):
        for row in range(3):
            for col in range(3):
                if board[row][col] == " ":
                    return False
        return True
   
    agent1_episodes = [episode() for _ in range(5000)]
    agent2_episodes = [episode() for _ in range(5000)]

    for i in range(5000):
        board = [[" " for _ in range(3)] for _ in range(3)]
        current_player = 'X'
        game_over = False
        while not game_over:
            if current_player == 'X':
                available_moves = [(row, col) for row in range(3) for col in range(3) if board[row][col] == " "]
                move = random.choice(available_moves)
                state_before = copy.deepcopy(board)
                board[move[0]][move[1]] = 'X'
                agent1_episodes[i].state.append((state_before, move))
                if check_win(board, 'X'):
                    agent1_episodes[i].reward = 1
                    agent2_episodes[i].reward = -1
                    game_over = True
                elif is_board_full(board):
                    agent1_episodes[i].reward = 0
                    agent2_episodes[i].reward = 0
                    game_over = True
                if not game_over:
                    current_player = 'O'
            if current_player == 'O':
                available_moves = [(row, col) for row in range(3) for col in range(3) if board[row][col] == " "]
                move = random.choice(available_moves)
                state_before = copy.deepcopy(board)
                board[move[0]][move[1]] = 'O'
                agent2_episodes[i].state.append((state_before, move))
                if check_win(board, 'O'):
                    agent2_episodes[i].reward = 1
                    agent1_episodes[i].reward = -1
                    game_over = True
                elif is_board_full(board):
                    agent1_episodes[i].reward = 0
                    agent2_episodes[i].reward = 0
                    game_over = True
                if not game_over:
                    current_player = 'X'
    
    def update_q(episode):
        reward = episode.reward
        local_Q = {}

        for state, action in reversed(episode.state):

            state_key = tuple(tuple(row) for row in state)

            old_q = Q.get((state_key, action), 0)

            new_q = old_q + ALPHA * (reward - old_q)

            local_Q[(state_key, action)] = new_q

            reward *= 0.9   # discount

        Q.update(local_Q)
    print('Training complete')

        
    for ep in agent1_episodes:
        update_q(ep)
    for ep in agent2_episodes:
        update_q(ep)



def ai_move(board,epsilon = 0.2):
    available_moves = [(row, col) for row in range(3) for col in range(3) if board[row][col] == " "]

    if random.random() < epsilon:
        return random.choice(available_moves)
    else:
        best_score = float('-inf')
        move = None
        for row in range(3):
            for col in range(3):
                if board[row][col] == " ":
                    state_key = tuple(tuple(r) for r in board)
                    score = Q.get((state_key, (row, col)), 0)
                    if score > best_score:
                        best_score = score
                        move = (row, col)
        if move:
            return move
        else:
            return random.choice[available_moves]
