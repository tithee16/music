import tkinter as tk
from ttkthemes import themed_tk
from tkinter import ttk
from PIL import Image, ImageTk

class MediaPlayer:
    def __init__(self, window):
        style = ttk.Style()
        style.theme_use("breeze")

        background = "grey"

        style.configure("Tscale", background = background)

        self.root = window
        self.root.configure(bg = "black")

        self.music_image = Image.open('images/bg.jpg')
        self.music_image = self.music_image.resize((40,40))
        self.music_image = ImageTk.PhotoImage(self.music_image)

        self.repeat_icon = Image.open('images/repeat.png')
        self.repeat_icon = self.repeat_icon.resize((40, 40))
        self.repeat_icon = ImageTk.PhotoImage(self.repeat_icon)

        self.repeat1_icon = Image.open('images/repeat1.png')
        self.repeat1_icon = self.repeat1_icon.resize((40, 40))
        self.repeat1_icon = ImageTk.PhotoImage(self.repeat1_icon)

        self.play_icon = Image.open('images/play.png')
        self.play_icon = self.play_icon.resize((90, 90))
        self.play_icon = ImageTk.PhotoImage(self.play_icon)

        self.pause_icon = Image.open('images/pause.png')
        self.pause_icon = self.pause_icon.resize((90, 90))
        self.pause_icon = ImageTk.PhotoImage(self.pause_icon)

        self.next_icon = Image.open('images/next.png')
        self.next_icon = self.next_icon.resize((70, 70))
        self.next_icon = ImageTk.PhotoImage(self.next_icon)

        self.previous_icon = Image.open('images/previous.png')
        self.previous_icon = self.previous_icon.resize((70, 70))
        self.previous_icon = ImageTk.PhotoImage(self.previous_icon)

        self.stop_icon = Image.open('images/stop.png')
        self.stop_icon = self.stop_icon.resize((90, 90))
        self.stop_icon = ImageTk.PhotoImage(self.stop_icon)

        self.speaker_icon = Image.open('images/speaker.png')
        self.speaker_icon = self.speaker_icon.resize((30, 30))
        self.speaker_icon = ImageTk.PhotoImage(self.speaker_icon)

        self.mute_icon = Image.open('images/mute.png')
        self.mute_icon = self.mute_icon.resize((30, 30))
        self.mute_icon = ImageTk.PhotoImage(self.mute_icon)

        self.delete_icon = Image.open('images/delete.png')
        self.delete_icon = self.delete_icon.resize((30, 30))
        self.delete_icon = ImageTk.PhotoImage(self.delete_icon)

        self.delete_all_icon = Image.open('images/delete2.png')
        self.delete_all_icon = self.delete_all_icon.resize((30, 30))
        self.delete_all_icon = ImageTk.PhotoImage(self.delete_all_icon)

        self.add_song_icon = Image.open('images/song.png')
        self.add_song_icon = self.add_song_icon.resize((30, 30))
        self.add_song_icon = ImageTk.PhotoImage(self.add_song_icon)

        self.multiple_song_icon = Image.open('images/song2.png')
        self.multiple_song_icon = self.multiple_song_icon.resize((30, 30))
        self.multiple_song_icon = ImageTk.PhotoImage(self.multiple_song_icon)

        self.shuffle_icon = Image.open('images/shuffle.png')
        self.shuffle_icon = self.shuffle_icon.resize((40, 40))
        self.shuffle_icon = ImageTk.PhotoImage(self.shuffle_icon)

        self.auto_play_icon = Image.open('images/auto_play.png')
        self.auto_play_icon = self.auto_play_icon.resize((40, 50))
        self.auto_play_icon = ImageTk.PhotoImage(self.auto_play_icon)

        self.auto_play_not_icon = Image.open('images/auto_play_not.png')
        self.auto_play_not_icon = self.auto_play_not_icon.resize((40, 40))
        self.auto_play_not_icon = ImageTk.PhotoImage(self.auto_play_not_icon)

        self.songs_list = tk.Listbox(self.root, width = 30, height = 18, bg = "black", fg = "blue", relief = "flat", selectbackground ="grey")
        self.songs_list.place(x=520, y=60)

        self.time_elapsed_label = tk.Label(self.root, text="00:00", fg="black", background = background, activebackground = background, padx = 5)
        self.time_elapsed_label.place(x=10, y=400)

        self.music_duration_label = tk.Label(self.root, text = "00:00", fg="black", background = background, activebackground = background, padx = 15)
        self.music_duration_label.place(x=460, y=400)


if __name__ == '__main__':
    window = themed_tk.ThemedTk()
    window.title("Music Player")
    window.maxsize(width = 750,height = 550)
    window.minsize(width = 540,height = 550)

    x = MediaPlayer(window)
    window.mainloop()

