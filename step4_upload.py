import os
import pickle
import google_auth_oauthlib.flow
import googleapiclient.discovery
import googleapiclient.http
from google.auth.transport.requests import Request

def run():
    video_path = "output/videos/final_video.mp4"
    
    if not os.path.exists(video_path):
        print("Video file nahi mili!")
        return

    # Script se title aur description automatically lena
    with open("output/script.txt", "r") as f:
        script = f.read()
    
    title = "AI Facts Daily 🤖"
    description = ""
    for line in script.split('\n'):
        if line.startswith("Title:"):
            title = line.replace("Title:", "").strip()
        if line.startswith("Hook:"):
            description = line.replace("Hook:", "").strip()

    full_description = f"""{description}

{script}

🔔 Subscribe for daily AI facts!
#AI #Technology #Facts #Trending #ArtificialIntelligence #Tech2026"""

    # Token save karo — baar baar login nahi karna padega
    creds = None
    if os.path.exists("youtube_token.pickle"):
        with open("youtube_token.pickle", "rb") as token:
            creds = pickle.load(token)
    
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = google_auth_oauthlib.flow.InstalledAppFlow.from_client_secrets_file(
                "youtube_credentials.json",
                scopes=["https://www.googleapis.com/auth/youtube.upload"]
            )
            creds = flow.run_local_server(port=0)
        with open("youtube_token.pickle", "wb") as token:
            pickle.dump(creds, token)

    youtube = googleapiclient.discovery.build("youtube", "v3", credentials=creds)

    request = youtube.videos().insert(
        part="snippet,status",
        body={
            "snippet": {
                "title": title,
                "description": full_description,
                "tags": ["AI", "artificial intelligence", "facts", "technology", "trending", "tech2026", "AINews", "science"],
                "categoryId": "28",
                "defaultLanguage": "en"
            },
            "status": {
                "privacyStatus": "public",
                "selfDeclaredMadeForKids": False
            }
        },
        media_body=googleapiclient.http.MediaFileUpload(video_path, chunksize=-1, resumable=True)
    )

    print("📤 Uploading to YouTube...")
    response = request.execute()
    print("✅ Upload complete!")
    print("🎬 Title:", title)
    print("🔗 https://youtube.com/watch?v=" + response["id"])

if __name__ == "__main__":
    run()