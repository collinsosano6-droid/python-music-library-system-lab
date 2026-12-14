# Music Library System

## Description
A Python `Song` class for MusicTech Innovations' music library. Each song stores
a name, artist, and genre, while class attributes track library-wide insights:
total songs, unique artists and genres, and song counts per genre and artist.

## Features
- Create `Song` objects with a name, artist, and genre
- `Song.count`: total number of songs
- `Song.genres` / `Song.artists`: unique lists, no duplicates
- `Song.genre_count` / `Song.artists_count`: songs per genre / artist
- Class methods update everything automatically when a song is created

## Installation
```bash
git clone <your-fork-url>
cd python-music-library-system-lab
pipenv install
pipenv shell
```

## Usage
```python
from lib.song import Song

Song("99 Problems", "Jay-Z", "Rap")
Song("Halo", "Beyonce", "Pop")

print(Song.count)          # 2
print(Song.genre_count)    # {'Rap': 1, 'Pop': 1}
```

## Running the tests
```bash
pytest -v
```

## Author
Collins Osano