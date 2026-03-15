from yt_dlp import YoutubeDL

url = input("Enter YouTube URL: ")

ydl = YoutubeDL({'quiet': True})
info = ydl.extract_info(url, download=False)

print(f"\nTitle: {info['title']}")
print(f"Duration: {info['duration_string']}")
print(f"Uploader: {info['uploader']}")

print("\nAvailable formats:")
for f in info['formats'][:15]:  # show first 15
    print(f"  {f.get('format_id')} | {f.get('format_note','?')} | {f.get('ext')}")

choice = input("\nEnter format ID (or press Enter for best): ").strip()
format_choice = choice if choice else 'bestvideo+bestaudio/best'

ydl_opts = {
    'format': format_choice,
    'outtmpl': '%(title)s.%(ext)s',
}

with YoutubeDL(ydl_opts) as ydl:
    ydl.download([url])