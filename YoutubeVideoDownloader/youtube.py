from pytube import YouTube
import tkinter as tk
from tkinter import filedialog

def download_video(url, save_path):
    try:
        yt = YouTube(url) #this will grab the instance of the YouTube video based on the url that well pass
        streams = yt.streams.filter(progressive=True, file_extension="mp4") #to specify the stream to download, we have access to all different streams
        highest_res_stream = streams.get_highest_resolution()
        highest_res_stream.download(output_path=save_path)
        print("Video Downloaded Successfully")


    except Exception as e:
        print(e)

#url = "https://www.youtube.com/watch?v=GY16rGSEEmU&list=RDMMGY16rGSEEmU&start_radio=1"
#save_path = "C:/Users/Admin/Downloads"
#download_video(url, save_path)

def open_file_dialogue():
    folder = filedialog.askdirectory()
    if folder:
        print(f'Selected folder: {folder}')

    return folder


if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()

    video_url = input("Please Enter a YouTube url: ")
    save_dir = open_file_dialogue()

    if not save_dir:
        print("Started Download.......")
        print("Invalid save location")
    else:
        download_video(video_url, save_dir)

