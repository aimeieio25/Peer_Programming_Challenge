from lib.music_tracker import MusicTracker 
import pytest

#As a user
#So that I can keep track of my music listening
#I want to add tracks I've listened to and see a list of them.


def test_list_empty():
    tracker = MusicTracker()
    assert tracker.list_songs() == []






    #tracker = MusicTracker("")
    #with pytest.raises(Exception) as e:
    #    check_if_empty = []
    # message = str(e.value)
    #assert message == "List is empty atm" lol
    

def test_add_a_Song():
    tracker = MusicTracker()
    assert tracker.add_song ("Party in the usa") == ["Party in the usa"]

    

def test_add_multiple_songs():
    tracker = MusicTracker()
    
    assert tracker.add_song ("Party in the usa") == ["Party in the usa"]
    assert tracker.add_song ("One way") == ["Party in the usa","One way"]

def test_list_songs():
    tracker = MusicTracker()
    tracker.add_song ("Bees in the trap")
    assert tracker.list_songs() == ["Bees in the trap"]
