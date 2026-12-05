class Playlist:
    def __init__(self):
        self.list= {}
        
    def add(self, song):
        x = song.title.lower()
        self.list(x) == song
        
    def getByTitle(self,title):
        return self.list.get(title.lower(), None)
        
    def getAll(self):
        return list(self.list.values())
        
    def removeByTitle(self, title):
        x = song.title.lower()
        if x in self.list:
            del self.list[x]
            return True
        return False
        
    def count(self): 
        return len(self.list)
#idk what to do with it now <3
#kulang ba? shhshshshshsh
