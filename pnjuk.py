import tkinter as tk
from tkinter import messagebox
import random
import time
import pygame
from PIL import Image, ImageTk



class FishGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Fish Catching Game 🐟")




        pygame.mixer.init()
        self.game_over_sound = "game-over-arcade-6435.mp3"
        self.level_complete_sound = "level-up-47165.mp3"
        self.catch_fish_sound = "fish-splashing-release-1-96870.mp3"  


        self.levels = [
            {"level": 1, "time_limit": 10, "target_fish": 3},
            {"level": 2, "time_limit": 8, "target_fish": 5},
            {"level": 3, "time_limit": 6, "target_fish": 7},
            {"level": 4, "time_limit": 4, "target_fish": 10},
            {"level": 5, "time_limit": 3, "target_fish": 15},
        ]
        self.current_level = 0
        self.caught_fish = 0
        self.score = 0
        self.time_remaining = 0
        self.running = False



        self.background_image = Image.open("background.jpg")
        self.background_photo = ImageTk.PhotoImage(self.background_image)
        self.background_label = tk.Label(root, image=self.background_photo)
        self.background_label.place(relwidth=1, relheight=1)




        self.title_label = tk.Label(root, text="Fish Catching Game 🐟", font=("Arial", 24), bg="lightblue", relief="solid")
        self.title_label.pack(pady=10)



        self.instructions_label = tk.Label(root, text="Press 'Catch Fish' when a fish appears!", font=("Arial", 14), bg="lightblue")
        self.instructions_label.pack(pady=5)



        self.timer_label = tk.Label(root, text="Time: 0", font=("Arial", 18), bg="lightblue")
        self.timer_label.pack(pady=5)



        self.fish_label = tk.Label(root, text="", font=("Arial", 36), bg="lightblue")
        self.fish_label.pack(pady=10)



        self.catch_button = tk.Button(root, text="Catch Fish!", font=("Arial", 18), command=self.catch_fish, state=tk.DISABLED, bg="skyblue", relief="raised")
        self.catch_button.pack(pady=10)



        self.start_button = tk.Button(root, text="Start Game", font=("Arial", 18), command=self.start_game, bg="green", fg="white", relief="raised")
        self.start_button.pack(pady=10)



        self.level_label = tk.Label(root, text="Level: 0", font=("Arial", 18), bg="lightblue")
        self.level_label.pack(pady=5)



        self.score_label = tk.Label(root, text="Score: 0", font=("Arial", 18), bg="lightblue")
        self.score_label.pack(pady=5)



        self.combo_label = tk.Label(root, text="Combo: 0", font=("Arial", 18), bg="lightblue")  
        self.combo_label.pack(pady=5)



        self.combo_count = 0
        self.last_catch_time = None


    def start_game(self):
        self.current_level = 0
        self.score = 0
        self.update_score()
        self.next_level()



    def next_level(self):
        if self.current_level < len(self.levels):
            self.current_level += 1
            self.caught_fish = 0
            level_info = self.levels[self.current_level - 1]
            self.time_remaining = level_info["time_limit"]
            self.update_level()
            self.start_timer()
        else:
            messagebox.showinfo("Game Over", f"Congratulations! You completed all levels with a score of {self.score}!")



    def update_level(self):
        self.level_label.config(text=f"Level: {self.current_level}")



    def update_score(self):
        self.score_label.config(text=f"Score: {self.score}")



    def update_combo(self):
        self.combo_label.config(text=f"Combo: {self.combo_count}")



    def start_timer(self):
        self.running = True
        self.catch_button.config(state=tk.NORMAL)
        self.update_timer()
        self.spawn_fish()



    def update_timer(self):
        if self.running and self.time_remaining > 0:
            self.timer_label.config(text=f"Time: {self.time_remaining}")
            self.time_remaining -= 1
            self.root.after(1000, self.update_timer)
        elif self.time_remaining == 0:
            self.running = False
            self.catch_button.config(state=tk.DISABLED)
            pygame.mixer.Sound(self.game_over_sound).play()
            messagebox.showinfo("Time's Up!", "You ran out of time!")
            self.next_level()



    def spawn_fish(self):
        if self.running:
            fish_type = random.choice(["🐟", "🐠", "🐡", "🦈", "🐬"])
            self.fish_label.config(text=fish_type)



    def catch_fish(self):
        current_time = time.time()
        if self.running:
            self.caught_fish += 1
            self.fish_label.config(text="")
            pygame.mixer.Sound(self.catch_fish_sound).play()  
            level_info = self.levels[self.current_level - 1]

           

            if self.last_catch_time and current_time - self.last_catch_time <= 2:
                self.combo_count += 1
                self.score += self.combo_count  
            else:
                self.combo_count = 1



            self.last_catch_time = current_time
            self.update_combo()
            self.update_score()



            if self.caught_fish >= level_info["target_fish"]:
                self.running = False
                self.catch_button.config(state=tk.DISABLED)
                pygame.mixer.Sound(self.level_complete_sound).play()
                messagebox.showinfo("Level Complete!", f"You completed Level {self.current_level}!")
                self.next_level()
            else:
                self.spawn_fish()



if __name__ == "__main__":
    root = tk.Tk()
    game = FishGame(root)
    root.mainloop()
