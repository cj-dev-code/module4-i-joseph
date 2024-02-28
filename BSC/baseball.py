import re
import sys
import os

class Player:
    def __init__(self, playername, bats, hits, runs):
        self._playername = playername
        self._bats = bats
        self._hits = hits
        self._runs = runs
        self._batting_average = self._hits/self._bats

    def __str__(self):
        return f"{self._playername}: {round(self._batting_average,3):.3f}"

    def __lt__(self, other):
        return self._batting_average < other._batting_average

    

def read_file_content(file_path):
    try:
        with open(file_path, 'r') as file:
            content = file.read()
        return content
    except FileNotFoundError:
        return f"File not found: {file_path}"
    except Exception as e:
        return f"An error occurred: {str(e)}"

def extract_player_names(data):
    # Define a pattern to match player names
    pattern = re.compile(r'^([A-Za-z]+\s[A-Za-z]+)', flags=re.MULTILINE)

    # Use re.findall to find all occurrences of player names in the data
    player_names = pattern.findall(data)

    return player_names


def player_stats(data, player_name):
    # Define a pattern to match the player's at-bats, hits, and runs information
    pattern = re.compile(fr'{re.escape(player_name)} batted (\d+) times with (\d+) hits and (\d+) runs')

    # Use re.findall to find all occurrences of the pattern in the data
    matches = pattern.findall(data)

    # Extract at-bats, hits, and runs from matches
    at_bats_list, hits_list, runs_list = zip(*matches)

    # Convert the lists to integers and sum them up
    total_at_bats = sum(map(int, at_bats_list))
    total_hits = sum(map(int, hits_list))
    total_runs = sum(map(int, runs_list))

    return total_at_bats, total_hits, total_runs

def main():
    # Check if a command line argument is provided
    if len(sys.argv) != 2:
        print("Usage: python script.py <file_path>")
        sys.exit(1)

    # Get the provided file path from command line argument
    file_path = sys.argv[1]

    # Check if the provided path is a valid file
    if not os.path.isfile(file_path):
        print(f"Error: '{file_path}' is not a valid file path.")
        sys.exit(1)

    # If the file path is valid, print some information or perform further actions
    print(f"Processing file: {file_path}")

    data = read_file_content(file_path)
    all_player_names = set(extract_player_names(data))
    players = []
    for name in all_player_names:
        try:
            stats = player_stats(data, name)
            players.append(Player(name, *stats))
        except Exception as e:
            print(name + ":", e)
    
    players.sort(reverse=True)

    with open('output.txt', 'w'):
        pass

    with open('output.txt', 'w') as file:
        for player in players:
            print(player, file=file)
if __name__ == "__main__":
    main()
