# trish aubrey malaca
import os
import time

class Playlist:
    def __init__(self):
        self.songs= []
        
    def add(self, song):
        self.songs.append(song)
        
    def getByTitle(self,title):
        for song in self.songs:
            if song.title.lower() == title.lower():
                return song
        return None
        
        
    def getAll(self):
        return self.songs
        
    def removeByTitle(self, title):
        for song in self.songs:
            self.songs.remove(song)
            return True
        return False
        
    def count(self): 
        return len(self.songs)
    
class Songs():
    def __init__(self, title, artist, album, duration, year):
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration
        self.year = year

    def __str__(self):
        return f"{self.title} - {self.artist}"

Pname = input("Hi there! What would you like us to call you?: ")
print(f"That's a nice name, {Pname}!")
time.sleep(2)
playlistName = input("To start off creating your playlist, what would you like to name it?: ")
playlist = Playlist()
print()

def clear_display():
    os.system('cls' if os.name == 'nt' else 'clear')

while True:
    time.sleep(1)
    print(f"What do you want to do with your playlist? Would you like to:")
    time.sleep(1)
    print(f" A. Add a song")
    time.sleep(1)
    print(f" B. Remove a song")
    time.sleep(1)
    print(f" C. Show playlist")
    time.sleep(1)
    print(f" D. Exit")
    time.sleep(1)
    to_do = input("A/B/C/D: ").lower()
    print()

    if to_do == "a":
        clear_display()
        title = input("Enter the title of the song: ")
        artist = input("Enter the artist who wrote the song: ")
        album = input("Enter the album of the song: ").lower()
        duration = input("Enter the duration of the song: ")
        year = input("Enter the year the song was created: ")

        song = Songs(title, artist, album, duration, year)
        playlist.add(song)
        print(f"{title} by {artist} has been added to {playlistName}!")
        print()

    elif to_do == "b":
        clear_display()
        title = input("Enter the title of the song you wish to remove: ")
        found = False

        for song in playlist.songs:
            if song.title == title:
                found = True
        
        if found:
            playlist.removeByTitle(title)
            artist = input("Enter the artist of the song you wish to remove: ")
            print(f"{title} by {artist} has been removed from {playlistName}.")
            print()
        else:
            print(f"Sorry, but it seems that the song is not in {playlistName}.")
            print()

    elif to_do == "c":
        clear_display()
        isthereasong = playlist.count()
        if isthereasong > 0:
            print(f"Here are the songs in {playlistName}:")
            for song in playlist.getAll():
                time.sleep(1)
                print(song)
        else:
            print(f"There are currently no songs in {playlistName}.")
        print()

    elif to_do == "d":
        print("Alright, see you!")
        print("Exiting . . .")
        break

    else:
        print("Invalid! Please select A, B, C, or D.")
