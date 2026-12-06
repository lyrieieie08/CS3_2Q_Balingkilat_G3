#Mesiah Gail M. Panahon
class Songs():        #add yung (Playlist), di ko malagay me selp cazi di gagana sa gdb
    def __init__(self, title, artist, album, duration, year):
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration
        self.year = year

    def __str__(self):
        return f"{self.title} - {self.artist}"

