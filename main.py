from pytubefix import YouTube
from pytubefix.cli import on_progress

def download_video():
    url = input("Enter the YouTube video URL: ")
    
    try:
        print("Fetching video info...")
        yt = YouTube(url, on_progress_callback=on_progress)
        
        print(f"Title: {yt.title}")
        print(f"Views: {yt.views}")
        
        # Get the highest resolution stream that has both video and audio
        stream = yt.streams.get_highest_resolution()
        
        print(f"Downloading '{yt.title}' in {stream.resolution}...")
        stream.download()
        
        print("\nDownload completed successfully!")
        
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    download_video()