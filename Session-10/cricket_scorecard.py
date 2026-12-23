# Task 1: tuple of 11 players

team_players = (
    "Rohit Sharma",
    "Virat Kohli",
    "Shubman Gill",
    "KL Rahul",
    "Hardik Pandya",
    "Shreyas Iyer",
    "Ravindra Jadeja",
    "Ms Dhoni",
    "Jasprit Bumrah",
    "Mohammad Shami",
    "Mohammad Siraj"
)

print("----- CRICKET TEAM PLAYERS -----")

print("Openers:", team_players[0:2])

print("Middle Order:", team_players[2:7])

print("Last 3 Players:", team_players[-3:])

print("Captain:", team_players[0])

print("Last Player:", team_players[-1])


# Task 2: Create tuple of player runs

team_runs = (
    85,
    45,
    72,
    30,
    55,
    90,
    25,
    40,
    15,
    10,
    5
)

highest = 0

for runs in team_runs:

    if runs > highest:
        highest = runs

top_index = team_runs.index(highest)

print("\n----- TOP SCORER -----")

print("Highest Score:", highest)

print("Top Scorer:", team_players[top_index])


# Task 3: Create reserves tuple

reserves = (
    "Ishan",
    "Axar",
    "Kuldeep"
)

full_squad = team_players + reserves

print("\n----- FULL SQUAD -----")

print("Squad Size:", len(full_squad))

for player in full_squad:
    print(player)


# Task 4: Replace player number 7

players_list = list(team_players)

players_list[6] = reserves[0]

team_players = tuple(players_list)


# Final Scorecard

print("\n----- FINAL SCORECARD -----")

total_runs = 0

for player, runs in zip(team_players, team_runs):

    print(player, "-", runs)

    total_runs = total_runs + runs

print("Total Runs:", total_runs)