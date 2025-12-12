import os, random, time

def get_random_song():
    folder = "songs"
    files = os.listdir(folder)
    song_file = random.choice(files)
    with open(os.path.join(folder, song_file), "r", encoding="utf-8") as f:
        return f.read()

lyrics = get_random_song()
lines = lyrics.split('\n')

for line in lines:
    for letter in line:
        print(letter, end='', flush=True)
        time.sleep(0.05)  # Delay of 0.05 seconds between each letter
    print()  # Newline after each line
    time.sleep(0.3)  # Delay of 0.3 seconds between each line

