from __future__ import annotations
import random
import heapq
from dataclasses import dataclass
from typing import List, Optional, Dict, Any

# ----------------------------
# Song Class
# ----------------------------
@dataclass(eq=True, frozen=True)
class Song:
    id: int
    title: str
    artist: str
    album: str
    duration_sec: int

    def pretty_duration(self) -> str:
        m, s = divmod(self.duration_sec, 60)
        return f"{m}:{s:02d}"

    def __str__(self) -> str:
        return f"[{self.id}] {self.title} — {self.artist} ({self.album}, {self.pretty_duration()})"

# ----------------------------
# Library (Week 1: Lists & Reports)
# ----------------------------
class Library:
    def __init__(self, songs: List[Song]):
        self.songs: List[Song] = songs[:]
        self.by_id: Dict[int, Song] = {s.id: s for s in songs}

    def get(self, song_id: int) -> Optional[Song]:
        return self.by_id.get(song_id)

    def filter_by_artist(self, artist: str) -> List[Song]:
        return [s for s in self.songs if s.artist.lower() == artist.lower()]

    def report(self) -> None:
        print("=== Library Report ===")
        artists = sorted(set(s.artist for s in self.songs))
        for artist in artists:
            count = len(self.filter_by_artist(artist))
            print(f"{artist}: {count} songs")

# ----------------------------
# Playlist using Linked List (Week 4)
# ----------------------------
class PlaylistNode:
    def __init__(self, song: Song):
        self.song = song
        self.next: Optional[PlaylistNode] = None
        self.prev: Optional[PlaylistNode] = None

class Playlist:
    def __init__(self):
        self.head: Optional[PlaylistNode] = None
        self.tail: Optional[PlaylistNode] = None
        self.current: Optional[PlaylistNode] = None

    def add_song(self, song: Song):
        node = PlaylistNode(song)
        if not self.head:
            self.head = self.tail = node
        else:
            assert self.tail
            self.tail.next = node
            node.prev = self.tail
            self.tail = node

    def start(self):
        self.current = self.head

    def next_song(self):
        if self.current and self.current.next:
            self.current = self.current.next
        else:
            print("End of playlist.")

    def prev_song(self):
        if self.current and self.current.prev:
            self.current = self.current.prev
        else:
            print("Start of playlist.")

    def show_current(self):
        if self.current:
            print(f"Now Playing: {self.current.song}")
        else:
            print("No song selected.")

# ----------------------------
# Stacks & Queues (Week 5)
# ----------------------------
class PlayNextQueue:
    def __init__(self):
        self.queue: List[Song] = []

    def add(self, song: Song):
        self.queue.append(song)

    def pop(self) -> Optional[Song]:
        return self.queue.pop(0) if self.queue else None

class PartyModePriorityQueue:
    def __init__(self):
        self.heap: List[Any] = []

    def upvote(self, priority: int, song: Song):
        heapq.heappush(self.heap, (-priority, song))

    def play(self) -> Optional[Song]:
        return heapq.heappop(self.heap)[1] if self.heap else None

class HistoryStack:
    def __init__(self):
        self.stack: List[Song] = []

    def push(self, song: Song):
        self.stack.append(song)

    def pop(self) -> Optional[Song]:
        return self.stack.pop() if self.stack else None

# ----------------------------
# Recursive Shuffle (Week 2)
# ----------------------------
def recursive_shuffle(songs: List[Song]) -> List[Song]:
    if len(songs) <= 1:
        return songs
    mid = random.randint(0, len(songs) - 1)
    return [songs[mid]] + recursive_shuffle(songs[:mid] + songs[mid+1:])

# ----------------------------
# Sample Songs
# ----------------------------
def build_sample_library() -> Library:
    songs = [
        Song(1, "Shape of You", "Ed Sheeran", "Divide", 233),
        Song(2, "Perfect", "Ed Sheeran", "Divide", 263),
        Song(3, "Photograph", "Ed Sheeran", "X", 258),
        Song(4, "Strip That Down", "Liam Payne", "First Time", 200),
        Song(5, "Polaroid", "Liam Payne", "LP1", 214),
        Song(6, "Pillowtalk", "Zayn Malik", "Mind of Mine", 230),
        Song(7, "Dusk Till Dawn", "Zayn Malik", "Icarus Falls", 239),
        Song(8, "Love Story", "Taylor Swift", "Fearless", 235),
        Song(9, "Blank Space", "Taylor Swift", "1989", 231),
        Song(10, "All Too Well", "Taylor Swift", "Red", 329),
        Song(11, "Levitating", "Dua Lipa", "Future Nostalgia", 203),
        Song(12, "New Rules", "Dua Lipa", "Dua Lipa", 209),
        Song(13, "Don't Start Now", "Dua Lipa", "Future Nostalgia", 183),
    ]
    return Library(songs)

# ----------------------------
# User Menu (Week 3)
# ----------------------------
def main():
    lib = build_sample_library()
    playlist = Playlist()
    queue = PlayNextQueue()
    party = PartyModePriorityQueue()
    history = HistoryStack()

    while True:
        print("\n=== Music Playlist Manager ===")
        print("1. Show Library Report")
        print("2. Filter Songs by Artist")
        print("3. Shuffle Library (Recursive)")
        print("4. Add Song to Playlist")
        print("5. Start Playlist")
        print("6. Next Song")
        print("7. Previous Song")
        print("8. Show Current Song")
        print("9. Play Next Queue")
        print("10. Party Mode (Priority Queue)")
        print("11. View History")
        print("0. Exit")

        choice = input("Enter choice: ")
        if choice == "1":
            lib.report()
        elif choice == "2":
            artist = input("Enter artist: ")
            for s in lib.filter_by_artist(artist):
                print(s)
        elif choice == "3":
            shuffled = recursive_shuffle(lib.songs)
            for s in shuffled:
                print(s)
        elif choice == "4":
            sid = int(input("Enter Song ID: "))
            song = lib.get(sid)
            if song:
                playlist.add_song(song)
                print("Added:", song)
        elif choice == "5":
            playlist.start()
            playlist.show_current()
        elif choice == "6":
            playlist.next_song()
            playlist.show_current()
        elif choice == "7":
            playlist.prev_song()
            playlist.show_current()
        elif choice == "8":
            playlist.show_current()
        elif choice == "9":
            sid = int(input("Enter Song ID to Queue: "))
            song = lib.get(sid)
            if song:
                queue.add(song)
            nxt = queue.pop()
            if nxt:
                history.push(nxt)
                print("Now Playing (Queued):", nxt)
        elif choice == "10":
            sid = int(input("Enter Song ID: "))
            song = lib.get(sid)
            if song:
                priority = int(input("Enter upvote count: "))
                party.upvote(priority, song)
            nxt = party.play()
            if nxt:
                history.push(nxt)
                print("Now Playing (Party Mode):", nxt)
        elif choice == "11":
            print("Listening History:")
            for s in reversed(history.stack):
                print(s)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()