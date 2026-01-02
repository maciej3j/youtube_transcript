from youtube_transcript_api import FetchedTranscript, YouTubeTranscriptApi
import pyperclip


def get_id_from_url(url: str):
    if "v=" in url:
        return url.split("v=")[1].split("&")[0]
    elif "be/" in url:
        return url.split("&")[1].split("?")[0]
    else:
        return url


def fetch_transcript(video_url: str):
    try:
        video_id = get_id_from_url(video_url)
        transcript_list = YouTubeTranscriptApi()
        fetched_transcript: FetchedTranscript = transcript_list.fetch(
            video_id, languages=("en", "pl")
        )
        full_text = " ".join(txt.text for txt in fetched_transcript.snippets)
        pyperclip.copy(full_text)
        print("Zapisano transkypcje do schowka.")
    except Exception as e:
        print(f"An error occurred: {e}")


def main():
    try:
        video_url = input("Please provide the YouTube link: ")
        fetch_transcript(video_url)
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
