print("Basketball Statistics Tracker")
print("--------------------------")

players = []


def get_player_stats():
    player_name = input("Enter player name: ")

    games = int(input("Enter games played: "))
    points = int(input("Enter total points: "))
    rebounds = int(input("Enter total rebounds: "))
    assists = int(input("Enter total assists: "))

    points_average = points / games
    rebounds_average = rebounds / games
    assists_average = assists / games

    player = {
        "name": player_name,
        "points": points_average,
        "rebounds": rebounds_average,
        "assists": assists_average
    }

    return player


def compare_players():
    for player in players:
        print("\nPlayer:", player["name"])
        print("Points per game:", round(player["points"], 2))
        print("Rebounds per game:", round(player["rebounds"], 2))
        print("Assists per game:", round(player["assists"], 2))


while True:
    print("\nMAIN MENU")
    print("1. Enter two players")
    print("2. View player comparison")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        players = []

        print("\nEnter Player 1 Stats")
        player1 = get_player_stats()
        players.append(player1)

        print("\nEnter Player 2 Stats")
        player2 = get_player_stats()
        players.append(player2)

        print("\nPlayers saved!")

    elif choice == "2":
        if len(players) == 2:
            print("\nPLAYER COMPARISON")
            compare_players()
        else:
            print("Enter two players first!")

    elif choice == "3":
        print("Thanks for using Basketball Statistics Tracker!")
        break

    else:
        print("Invalid choice. Try again.")
