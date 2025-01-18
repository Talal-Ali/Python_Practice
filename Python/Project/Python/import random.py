import random
import datetime

_input = str(input("Which of the text files do you want?     "))
if _input == "Monday":
    name = "g:/Python Pip/Textfiles/Weekday_Players_List.txt"
elif _input == "Weekend":
    name = "g:/Python Pip/Textfiles/Weekend_Players_List.txt"
elif _input == "All":
    name = "g:/Python Pip/Textfiles/Players.txt"

class Player:
    def __init__(self, name, points, age_class, occupation_class):
        self.name = name
        self.points = points
        self.age_class = age_class
        self.occupation_class = occupation_class
        self.is_captain = False
        self.team = None  # Initialize player's team as None
        self.join_preference = set()
        self.team_index = None  # Added to keep track of the player's team index

def load_players_from_file(filename):
    players = []
    try:
        with open(filename, 'r') as file:
            for line in file:
                data = line.strip().split(',')
                name = data[0]
                points = float(data[1])
                age_class = data[2]
                occupation_class = data[3]
                players.append(Player(name, points, age_class, occupation_class))
    except FileNotFoundError:
        print(f"File '{filename}' not found. Please create the file and add player data.")
    return players

def save_players_to_file(players):
    current_datetime = datetime.datetime.now()
    formatted_datetime = current_datetime.strftime("%Y%m%d%H%M%S")
    filename = f"G:/Python Pip/Textfiles/Today's_Players_{formatted_datetime}.txt"
    
    with open(filename, 'w') as file:
        for player in players:
            file.write(f"{player.name},{player.points},{player.age_class},{player.occupation_class}\n")

def assign_captains(players):
    players.sort(key=lambda x: (-x.points, x.age_class))
    captain_candidates = [player for player in players if player.points == players[0].points]
    captain = random.choice(captain_candidates)
    captain.is_captain = True
    return captain

def create_balanced_teams(players, team_sizes, randomize=False):
    if randomize:
        random.shuffle(players)

    players_copy = players[:]
    teams = [[] for _ in range(len(team_sizes))]
    team_total_points = [0] * len(team_sizes)

    for team in teams:
        captain = assign_captains(players_copy)
        team.append(captain)
        players_copy.remove(captain)
        team_total_points[teams.index(team)] += captain.points

    for i, player in enumerate(players_copy):
        min_diff = float('inf')
        best_team = None
        for j, team in enumerate(teams):
            if len(team) < team_sizes[j]:
                diff = abs(team_total_points[j] + player.points - (sum(team_total_points) // len(teams)))
                if diff < min_diff:
                    min_diff = diff
                    best_team = team
                    best_team_index = j
        
        if best_team:
            best_team.append(player)
            team_total_points[best_team_index] += player.points
            player.team = best_team
            player.team_index = best_team_index  # Update the player's team index

    return teams

def apply_player_join_prefs(players, join_prefs, team_sizes):
    join_preferences_dict = {}
    
    for pref in join_prefs:
        prefs = pref.split('&')
        if len(prefs) > 1:
            for name in prefs:
                join_preferences_dict[name] = set(prefs) - {name}
    
    assigned_players = set()
    
    for player in players:
        if player.name not in assigned_players:
            if player.name in join_preferences_dict:
                join_preference = join_preferences_dict[player.name]
                join_preference.add(player.name)
                team = [p for p in players if p.name in join_preference]
                
                if len(team) <= sum(team_sizes):
                    for p in team:
                        p.team = team
                        assigned_players.add(p.name)
    
    return players

def exchange_players_with_similar_points(players, team_sizes, teams):
    assigned_players = set()
    
    for i in range(len(players)):
        player1 = players[i]
        if player1.team is None:
            continue
        for j in range(i + 1, len(players)):
            player2 = players[j]
            if player2.team is None:
                continue
            
            if player1.team_index is not None and player1.team_index == player2.team_index:  # Check the team index
                team_index = player1.team_index  # Use the team index from player1
                team_size = team_sizes[team_index]
                total_points = sum(player.points for player in player1.team)
                target_points = total_points - player1.points + player2.points
                
                candidates = [p for p in players if p.team_index == team_index and abs(p.points - target_points) <= 1]
                
                for candidate in candidates:
                    if (total_points - candidate.points + player1.points) <= (team_size * 20):
                        player1.team.remove(player1)
                        player1.team.append(candidate)
                        candidate.team.remove(candidate)
                        candidate.team.append(player1)
                        return True
    
    return False

def reshuffle_teams(teams, team_sizes, previous_teams, max_attempts=100000000):
    all_players = [player for team in teams for player in team]

    for _ in range(max_attempts):
        random.shuffle(all_players)
        new_teams = create_balanced_teams(all_players, team_sizes)
        
        # Check if the new teams are unique and balanced
        unique_teams = tuple([tuple(team) for team in new_teams])
        is_balanced = all(abs(len(team) - size) <= 1 for team, size in zip(new_teams, team_sizes))
        
        # Check if the new teams match previously generated teams
        if unique_teams not in previous_teams and is_balanced:
            previous_teams.add(unique_teams)
            return new_teams  # If unique, balanced, and not in previous teams, return the new teams

    print("Could not find unique and balanced teams after multiple attempts.")
    return teams  # Return the original teams if uniqueness and balance cannot be achieved

def main():
    filename = name
    players = load_players_from_file(filename)
    previous_teams = set()  # Initialize a set to store previous team configurations

    while True:
        not_coming = input("Enter the names of players who aren't coming (comma-separated) or 'No one': ")
        if not_coming.lower() != 'no one':
            not_coming_names = not_coming.split(',')
            players = [player for player in players if player.name not in not_coming_names]

        num_players_left = len(players)
        print(f"Players left: {num_players_left}")

        team_sizes_input = input("Enter the number of players per team separated by hyphens (e.g., '7-7-7'): ")
        team_sizes = [int(size) for size in team_sizes_input.split('-')]

        if sum(team_sizes) != num_players_left:
            print("Team formation does not match the number of players. Please try again.")
        else:
            for player in players:
                player.team = None

            teams = create_balanced_teams(players, team_sizes)

            player_join_prefs = input("Enter player join preferences (e.g., 'Asir&Arib;Hayyan&Hassan'): ")
            join_prefs = player_join_prefs.split(';')
            players = apply_player_join_prefs(players, join_prefs, team_sizes)

            exchanged = exchange_players_with_similar_points(players, team_sizes, teams)

            if exchanged:
                print("Teams adjusted to accommodate join preferences.")
            else:
                print("No further adjustments can be made to balance teams.")

            print("\nTeam Roster:")
            for i, team in enumerate(teams, start=1):
                print(f"Team {i}:")
                for player in team:
                    if player.is_captain:
                        print(f"Captain: {player.name} (Points: {player.points})")
                    else:
                        print(f"Player: {player.name} (Points: {player.points})")
                print()

            save_players_to_file(players)

            while True:
                reshuffle_choice = input("Do you want to reshuffle the teams? (yes/no): ")
                if reshuffle_choice.lower() == 'yes':
                    teams = reshuffle_teams(teams, team_sizes, previous_teams)
                    print("\nTeams reshuffled.")
                    print("\nReshuffled Team Roster:")
                    for i, team in enumerate(teams, start=1):
                        print(f"Team {i}:")
                        for player in team:
                            if player.is_captain:
                                print(f"Captain: {player.name} (Points: {player.points})")
                            else:
                                print(f"Player: {player.name} (Points: {player.points})")
                        print()
                else:
                    break

        retry = input("Enter 'Retry' to try again or any other key to exit: ")
        if retry.lower() != 'retry':
            break

if __name__ == "__main__":
    main()