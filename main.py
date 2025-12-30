import os
import moviepy as mp


def videos (pasta):
  lista_videos = []
  for video in os.listdir(pasta):
    lista_videos.append(mp.VideoFileClip(f"./videos/split_videos/{video}"))
  return lista_videos

final_clip = mp.concatenate_videoclips(videos("./videos/split_videos/"))
final_clip.write_videofile("./videos/join_video/video_final.mp4", codec="libx264", audio_codec="aac")