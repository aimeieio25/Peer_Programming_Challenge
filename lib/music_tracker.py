
class MusicTracker:
    def __init__(self):
        self.song_list = []
        

    def check_if_empty(self):
        if self.song_list == []:
            raise Exception ("List is empty atm")
        
    def add_song(self,song):
        self.song_list.append(song)
        return self.song_list

    def list_songs(self):
        return self.song_list 






