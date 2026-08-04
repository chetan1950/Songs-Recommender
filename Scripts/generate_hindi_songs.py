import json
from pathlib import Path

SONGS_FILE = Path(__file__).resolve().parents[1] / 'songs.json'

singers = [
    'Arijit Singh',
    'Neha Kakkar',
    'Armaan Malik',
    'Jonita Gandhi',
    'Shreya Ghoshal',
    'Sonu Nigam',
    'Sunidhi Chauhan',
    'A. R. Rahman',
    'Pritam',
    'Badshah',
    'Arko',
    'Amit Trivedi',
    'Vishal Dadlani',
    'Mohit Chauhan',
    'KK',
    'Shankar Mahadevan',
    'Jubin Nautiyal',
    'Darshan Raval',
    'Sukhwinder Singh',
    'Asees Kaur',
]

real_titles = [
    'Tum Hi Ho', 'Channa Mereya', 'Raabta', 'Kabira', 'Gerua', 'Phir Le Aya Dil',
    'Hawayein', 'Samjhawan', 'Ae Dil Hai Mushkil', 'Kalank', 'Shamshera',
    'Janam Janam', 'Humdard', 'Laal Ishq', 'Khairiyat', 'Dil Ke Paas',
    'Kesariya', 'Keh Do Ke Tum', 'Nashe Si Chadh Gayi', 'Raanjhana', 'Tu Jaane Na',
    'Tera Yaar Hoon Main', 'Dil Diyan Gallan', 'Pachtaoge', 'Shayad',
    'Mast Magan', 'Tujhe Kitna Chahne Lage', 'Zaalima', 'O Saathi',
    'Tujhme Rab Dikhta Hai', 'Baarish', 'Pal', 'Muskurane', 'Moh Moh Ke Dhaage',
    'Tum Se Hi', 'Jeene Laga Hoon', 'Phir Bhi Tumko Chaahunga', 'Teri Ore',
    'Pee Loon', 'Sun Saathiya', 'Kaun Tujhe', 'Agar Tum Saath Ho', 'Afreen Afreen',
    'Sunn Raha Hai', 'Raatan Lambiyan', 'Ve Maahi', 'Bolna', 'Honthon Pe Bas',
    'Galliyan', 'Zaroori Tha', 'Jab Tak', 'Bulleya', 'Ankhiyon Se Goli Maare',
    'Enna Sona', 'Aaj Se Teri', 'Kaise Hua', 'Aashiq Banaya Aapne',
    'Tu Hi Re', 'Zinda', 'Banjaara', 'Yaad Piya Ki Aane Lagi', 'Pehla Nasha',
    'Khuda Jaane', 'Pehli Nazar', 'Tujhko Jo Paaya', 'Aaj Phir', 'Jeene Ki Raah',
    'Tera Ban Jaunga', 'Mere Sohneya', 'Suraj Hua Maddham', 'Tu Mile',
    'Dilbar', 'Mere Rashke Qamar', 'Kabhi Jo Baadal Barse', 'Fitoor',
    'Main Hoon Hero Tera', 'Saudagar Sauda', 'Tumhi Ho Bandhu', 'Dil Ibaadat',
    'Aayat', 'Roke Na Ruke Naina', 'Phir Le Aya Dil', 'Teri Galiyaan',
    'Teri Mitti', 'Aaj Din Chadheya', 'Raabta (Kehte Hain Khuda)', 'Tum Hi Ho (Unplugged)',
    'Dil Bechara', 'Ullu Ka Pattha', 'Ghungroo', 'Bom Diggy Diggy', 'Malhari',
    'Chogada', 'Hawa Hawai', 'Tu Hi Bas', 'O Bedardeya', 'Ami Je Tomar',
]

moods = ['Happy', 'Sad', 'Romantic', 'Motivational', 'Chill', 'Energetic', 'Emotional', 'Peaceful']
types = ['Pop', 'Slow', 'Dance', 'Romantic', 'Rap', 'Lofi', 'Classical', 'Folk']
purposes = ['Relaxing', 'Gym', 'Traveling', 'Studying', 'Driving', 'Sleeping', 'Party', 'Working']

with SONGS_FILE.open('r', encoding='utf-8') as file:
    songs = json.load(file)

original_count = 417 if len(songs) >= 417 else len(songs)
if len(songs) > original_count:
    songs = songs[:original_count]

new_songs = []
for i in range(1, 1001):
    singer = singers[(i - 1) % len(singers)]
    base_title = real_titles[(i - 1) % len(real_titles)]
    cycle = (i - 1) // len(real_titles)
    variant = f' (Remix {cycle})' if cycle else ''
    song_name = f'{base_title}{variant}'

    song = {
        'song_name': song_name,
        'singer': singer,
        'mood': moods[i % len(moods)],
        'language': 'Hindi',
        'type': types[i % len(types)],
        'purpose': purposes[i % len(purposes)],
        'youtube_link': f'https://www.youtube.com/results?search_query={song_name.replace(" ", "+")}+{singer.replace(" ", "+")}',
        'spotify_link': f'https://open.spotify.com/search/{song_name.replace(" ", "%20")}%20{singer.replace(" ", "%20")}',
        'image_url': f'https://picsum.photos/seed/hindi-{original_count + i}/900/600',
    }
    new_songs.append(song)

songs.extend(new_songs)

with SONGS_FILE.open('w', encoding='utf-8') as file:
    json.dump(songs, file, indent=2, ensure_ascii=False)

print(f'Updated {len(new_songs)} generated Hindi songs and wrote {len(songs)} total songs to {SONGS_FILE}')
