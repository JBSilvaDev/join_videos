import moviepy as mp



clip1 = mp.VideoFileClip("./videos/split_videos/video1.mp4")
clip2 = mp.VideoFileClip("./videos/split_videos/video2.mp4")


final_clip = mp.concatenate_videoclips([clip1, clip2])
final_clip.write_videofile("./videos/join_video/video_final.mp4", codec="libx264", audio_codec="aac")


