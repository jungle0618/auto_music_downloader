from pytubefix import YouTube, Playlist
from pytubefix.cli import on_progress
import os
import shutil
import re
from pydub import AudioSegment
pwd = os.getcwd()
def sanitize_filename(filename: str) -> str:
    filename = re.sub(r'[<>:"/\\|?*]', '_', filename)
    if len(filename) > 200:
        filename = filename[:200]
    return filename

def download_youtube_audio(youtube_url: str, download_dir: str = None) -> tuple[str, str]:
    try:
        print(f"📺 開始下載 YouTube 影片: {youtube_url}")
        
        # 建立 YouTube 物件
        yt = YouTube(youtube_url, on_progress_callback=on_progress)
        
        # 取得影片資訊
        video_title = sanitize_filename(yt.title)
        print(f"📹 影片標題: {yt.title}")
        print(f"⏱️ 影片長度: {yt.length} 秒")
        
        # 處理下載目錄路徑
        if download_dir is None:
            audio_dir = os.path.expanduser("~/Music")
        else:
            # 處理相對路徑和使用者目錄路徑
            audio_dir = os.path.expanduser(download_dir)
            audio_dir = os.path.abspath(audio_dir)
            # 標準化路徑格式
            audio_dir = os.path.normpath(audio_dir)

        os.makedirs(audio_dir, exist_ok=True)
        
        # 取得純音訊串流（最高品質）
        audio_stream = yt.streams.filter(only_audio=True).order_by('abr').desc().first()
        
        if not audio_stream:
            raise Exception("無法找到音訊串流")
        
        print(f"🎵 音訊品質: {audio_stream.abr}")
        
        # 下載音訊
        print(f"⬇️ 開始下載音訊...")
        downloaded_file = audio_stream.download(
            output_path=audio_dir,
            filename_prefix="yt_"
        )
        
        # 重新命名為 .mp3 (如果不是的話)
        file_name = f"yt_{video_title}.mp3"
        final_path = os.path.join(audio_dir, file_name)
        
        # 如果下載的檔案不是 mp3，進行轉換
        if not downloaded_file.endswith('.mp3'):
            print(f"🔄 轉換音訊格式為 MP3...")
            audio = AudioSegment.from_file(downloaded_file)
            audio.export(final_path, format="mp3")
            # 刪除原始檔案
            os.remove(downloaded_file)
        else:
            # 如果已經是 mp3，只需重新命名
            if downloaded_file != final_path:
                shutil.move(downloaded_file, final_path)
        
        print(f"✅ YouTube 音訊下載完成: {file_name}")
        return final_path, file_name
        
    except Exception as e:
        print(f"❌ YouTube 下載失敗: {str(e)}")
        raise Exception(f"YouTube 下載失敗: {str(e)}")

def download_all_video_from_playlist(playlist_url: str, download_dir: str = None):
    try:
        print(f"📺 開始下載 YouTube 播放清單: {playlist_url}")
        
        # 建立播放清單物件
        pl = Playlist(playlist_url)
        
        print(f"🎬 播放清單標題: {pl.title}")
        print(f"🎥 影片數量: {len(pl.video_urls)}")
        
        for video_url in pl.video_urls:
            download_youtube_audio(video_url, download_dir)
        
        print(f"✅ 播放清單所有影片音訊下載完成")
        
    except Exception as e:
        print(f"❌ 播放清單下載失敗: {str(e)}")
        raise Exception(f"播放清單下載失敗: {str(e)}")


if __name__ == "__main__":
    url = "https://www.youtube.com/watch?v=ZsvJUh03MwI&list=RDEMmKGq5l47gs19ehcXIftEXg&index=7&pp=8AUB0gcJCQMKAYcqIYzv"
    playlist_url = "https://www.youtube.com/playlist?list=PLkc6qZ_s5R1vIj_3GNgmIwf0teEEdCe6K"
    download_dir = "/home/piyanparty/Music/Morfonica"
    
    a = input("輸入 1 下載單一影片，輸入 2 下載播放清單: ")
    if a == "1":
        try:
            url
            url != ""
        except:
            url = input("輸入 YouTube 影片網址: ")
        try:
            download_dir
            download_dir != ""
        except:
            download_dir = input("輸入下載目錄 (預設為 ~/Music): ")
            if download_dir == "":
                download_dir = None

        download_youtube_audio(url, download_dir)
        exit()
    elif a == "2":
        try:
            playlist_url
            playlist_url != ""
        except:
            playlist_url = input("輸入 YouTube 播放清單網址: ")
        try:
            download_dir
            download_dir != ""
        except:
            download_dir = input("輸入下載目錄 (預設為 ~/Music): ")
            if download_dir == "":
                download_dir = None
        download_all_video_from_playlist(playlist_url, download_dir)
