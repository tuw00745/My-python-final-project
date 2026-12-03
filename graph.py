
import matplotlib.pyplot as plt



def display_comparison(player1, player2):

    categories = ["Points", "Rebounds", "Assists"]

    player1_stats = [
        player1["points"],
        player1["rebounds"],
        player1["assists"]
    ]

    player2_stats = [
        player2["points"],
        player2["rebounds"],
        player2["assists"]
    ]

    x = range(len(categories))
    width = 0.35

    plt.bar(
        [i - width/2 for i in x],
        player1_stats,
        width,
        label=player1["name"]
    )

    plt.bar(
        [i + width/2 for i in x],
        player2_stats,
        width,
        label=player2["name"]
    )

    plt.xlabel("Statistics")
    plt.ylabel("Average Per Game")
    plt.title("Basketball Player Comparison")
    plt.xticks(list(x), categories)
    plt.legend()
    plt.show()



def compare_players(players):

    print("\nAvailable Players:")

    for player in players:
        print(player["name"])

    player1_name = input("\nEnter the first player's name: ")
    player2_name = input("Enter the second player's name: ")

    player1 = None
    player2 = None

    if player1_name.lower() == player2_name.lower():
        print("Please select two different players.")
        return

    for player in players:
        if player["name"].lower() == player1_name.lower():
            player1 = player

        if player["name"].lower() == player2_name.lower():
            player2 = player

    if player1 is None or player2 is None:
        print("One or both players could not be found.")
        return

    display_comparison(player1, player2)



players = [
    {
        "name": "LeBron",
        "points": 25,
        "rebounds": 7,
        "assists": 8
    },
    {
        "name": "Curry",
        "points": 28,
        "rebounds": 5,
        "assists": 6
    },
    {
        "name": "Durant",
        "points": 27,
        "rebounds": 7,
        "assists": 5
    }
]



if __name__ == "__main__":
    compare_players(players)
