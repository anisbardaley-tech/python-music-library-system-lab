class Song:
    # Class attributes shared by all Song instances
    count = 0
    genres = []
    artists = []
    genre_count = {}
    artist_count = {}

    def __init__(self, name, artist, genre):
        self.name = name
        self.artist = artist
        self.genre = genre

        # Each helper runs automatically when a song is created
        self.add_song_to_count()
        self.add_to_genres()
        self.add_to_artists()
        self.add_to_genre_count()
        self.add_to_artists_count()

    def add_song_to_count(self):
        Song.count += 1

    def add_to_genres(self):
        if self.genre not in Song.genres:
            Song.genres.append(self.genre)

    def add_to_artists(self):
        if self.artist not in Song.artists:
            Song.artists.append(self.artist)

    def add_to_genre_count(self):
        Song.genre_count[self.genre] = Song.genre_count.get(self.genre, 0) + 1

    def add_to_artists_count(self):
        Song.artist_count[self.artist] = Song.artist_count.get(self.artist, 0) + 1


if __name__ == "__main__":
    s1 = Song("Halo", "Beyonce", "Pop")
    s2 = Song("Run This Town", "Jay-Z", "Rap")
    s3 = Song("Single Ladies", "Beyonce", "Pop")
    s4 = Song("Empire State of Mind", "Jay-Z", "Rap")
    s5 = Song("Ring the Alarm", "Beyonce", "R&B")

    print(Song.count)          # 5
    print(Song.genres)         # ['Pop', 'Rap', 'R&B']
    print(Song.artists)        # ['Beyonce', 'Jay-Z']
    print(Song.genre_count)    # {'Pop': 2, 'Rap': 2, 'R&B': 1}
    print(Song.artist_count)   # {'Beyonce': 3, 'Jay-Z': 2}