import random

def gen_secret():
    secret = []
    while len(secret) < 5:
        num = random.randint(1, 100)
        if num not in secret:
            secret.append(num)
    return secret


def get_player_ticket():
    nums = eval(input("Enter 5 numbers like [10,20,30,40,50]: "))
    return nums


n = int(input("Enter number of players: "))

players = []
scores = []

for i in range(1, n + 1):
    print(f"\nPlayer {i}")
    ticket = get_player_ticket()
    players.append(ticket)
    scores.append(0)


secret_numbers = gen_secret()

print("\n Game Started! Numbers will be announced one by one...\n")

for number in secret_numbers:
    print("Number announced:", number)

    for i in range(n):
        if number in players[i]:
            scores[i] += 1
            print(f"Player {i+1} got a match!")

    print()

max_score = max(scores)

print("Final Scores:")
for i in range(n):
    print(f"Player {i+1} matched {scores[i]} numbers")

if max_score == 0:
    print("No winner 😢")
else:
    winner = scores.index(max_score) + 1
    print(f"\n🏆 Player {winner} wins with {max_score} matches!")