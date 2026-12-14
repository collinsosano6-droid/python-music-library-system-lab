class Song:
    """Represents a song and tracks library-wide statistics across all songs."""

    # Class attributes: shared by every Song instance
    count = 0              # total number of songs created
    genres = []            # unique genres of all songs
    artists = []           # unique artists of all songs
    genre_count = {}       # songs per genre, e.g. {"Rap": 5, "Rock": 1}
    artists_count = {}     # songs per artist, e.g. {"Jay-Z": 40}
    artist_count = {}      # the lab's tests read this name; kept in sync below

    def __init__(self, name, artist, genre):
        """Create a song and update the class-level statistics."""
        self.name = name
        self.artist = artist
        self.genre = genre

        Song.add_song_to_count()
        Song.add_to_genres(genre)
        Song.add_to_artists(artist)
        Song.add_to_genre_count(genre)
        Song.add_to_artists_count(artist)

    @classmethod
    def add_song_to_count(cls):
        """Increment the total song count by one."""
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        """Add a genre to the genres list only if it isn't already there."""
        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist):
        """Add an artist to the artists list only if it isn't already there."""
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        """Increase a genre's count by 1, starting at 1 for a new genre."""
        cls.genre_count[genre] = cls.genre_count.get(genre, 0) + 1

    @classmethod
    def add_to_artists_count(cls, artist):
        """Increase an artist's count by 1, starting at 1 for a new artist."""
        cls.artists_count[artist] = cls.artists_count.get(artist, 0) + 1
        # The tests read Song.artist_count, so keep it in sync
        cls.artist_count[artist] = cls.artist_count.get(artist, 0) + 1