import random
import pandas as pd
def load_players_from_file(filename):
    filename = "Players.txt"
    players = []
    with open(filename, 'r') as file:
        for line in file:
            data = line.strip().split(',')
            name = data[0]
            rating = float(data[1])
            age_class = data[2]
            position = data[3]
            players.append({'player': name, 'rating': rating, 'age_class': age_class, 'position': position})
    return players

def find_teams(guess, num_teams, players_per_team):
    teams = [[] for _ in range(num_teams)]
    for i, player in enumerate(guess):
        teams[player - 1].append(df.loc[i])
    
    avgs = [sum([player['rating'] for player in team]) / len(team) for team in teams]
    max_diff = max(avgs) - min(avgs)
    return teams, max_diff

def print_teams(teams, max_diff):
    for i, team in enumerate(teams, start=1):
        print(f'Team {i}: {[player["player"] for player in team]}')
        print(f'Average rating: {sum([player["rating"] for player in team]) / len(team)}')
    print('Maximum difference in average ratings between teams:', max_diff)

filename = 'Players.txt'
players_data = load_players_from_file(filename)
df = pd.DataFrame(players_data)

# Define the number of teams and players per team
num_teams = 4
players_per_team = 5

# Generate initial guess (assign random team numbers to each player)
initial_guess = [random.randint(1, num_teams) for _ in range(len(df))]

# Find initial teams and maximum difference in average ratings
initial_teams, max_diff = find_teams(initial_guess, num_teams, players_per_team)
print('Initial Teams:')
print_teams(initial_teams, max_diff)

# Run optimization (this part is unchanged)
new_guess = initial_guess.copy()
best_guess = initial_guess.copy()
max_diff_best = max_diff.copy()
max_diff_list = [max_diff]
max_trials = 10000
count = 0
while count < max_trials and max_diff_best > 0:
    random.shuffle(new_guess)
    teams, max_diff = find_teams(new_guess, num_teams, players_per_team)
    max_diff_list.append(max_diff)
    if max_diff < max_diff_best:
        max_diff_best = max_diff
        best_guess = new_guess.copy()
    count += 1

print('\nOptimized Teams:')
teams_best, max_diff_best = find_teams(best_guess, num_teams, players_per_team)
print_teams(teams_best, max_diff_best)
