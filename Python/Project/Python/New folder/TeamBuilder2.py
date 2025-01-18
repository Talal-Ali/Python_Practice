import random
import pandas as pd

def load_players_from_file(filename):
    players = []
    with open(filename, 'r') as file:
        for line in file:
            data = line.strip().split(',')
            name = data[0]
            rating = float(data[1])
            players.append({'player': name, 'rating': rating})
    return players

def find_teams(guess):
    teams = [[] for _ in range(len(set(guess)))]  # Create empty lists for each team
    for i, player in enumerate(guess):
        teams[player - 1].append(df.loc[i])  # Assign players to their respective teams
    
    avgs = [sum([player['rating'] for player in team]) / len(team) for team in teams]
    max_diff = max(avgs) - min(avgs)
    return teams, max_diff

def print_teams(teams, max_diff):
    for i, team in enumerate(teams, start=1):
        print(f'Team {i}:')
        for player in team:
            print(f'{player["player"]} ({player["rating"]})')
        print(f'Average rating: {sum([player["rating"] for player in team]) / len(team)}')
    print('Maximum difference in average ratings between teams:', max_diff)

def assign_players_to_teams(players, guess):
    for player, team_number in players:
        index = df.index[df['player'] == player].tolist()[0]
        guess[index] = team_number
    return guess

filename = 'g:/Project/Python/New folder/Players.txt'
players_data = load_players_from_file(filename)
df = pd.DataFrame(players_data)

# Input formation from user
formation = input("Enter the formation (e.g., 3-3-3): ")
num_players_per_team = [int(num) for num in formation.split('-')]
total_players = sum(num_players_per_team)

# Generate initial guess (assign random team numbers to each player based on the formation)
initial_guess = []
for i, num_players in enumerate(num_players_per_team):
    initial_guess.extend([i + 1] * num_players)

# Allow players to join specific teams
join_input = input("Enter players who want to join a specific team (format: player1,player2(team_number)): ")
last_join_players = []
for join in join_input.split(','):
    try:
        players, team_str = join.split('(')
        player_names = players.split(',')
        team_number = int(team_str[:-1])  # Extract team number, excluding the closing parenthesis
        last_join_players.extend([(player, team_number) for player in player_names])
    except (ValueError, IndexError):
        print("Invalid input format. Please use the format: player1,player2(team_number)")

# Assign players to their teams
guess_with_players = assign_players_to_teams(last_join_players, initial_guess)

# Initialize max_diff before optimization loop
max_diff = float('inf')

# Run optimization
max_diff_best = max_diff
max_trials = 10000
count = 0
while count < max_trials and max_diff_best > 0.2:
    random.shuffle(guess_with_players)
    teams, max_diff = find_teams(guess_with_players)
    if max_diff < max_diff_best:
        max_diff_best = max_diff
        best_guess = guess_with_players.copy()
    count += 1

# Ensure teams have balanced sizes
while any(len(team) > total_players // len(num_players_per_team) for team in teams):
    for i, team in enumerate(teams):
        while len(team) > total_players // len(num_players_per_team):
            # Randomly select a player to remove from the team
            player_index = random.randint(0, len(team) - 1)
            team.pop(player_index)

print('\nOptimized Teams:')
teams_best, max_diff_best = find_teams(best_guess)
print_teams(teams_best, max_diff_best)
