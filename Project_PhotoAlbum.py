import tkinter as tk
import time
import os
from PIL import Image,ImageTk

# Main Window
root=tk.Tk()
root.title("Photo Slideshow Album")
root.geometry("900x900")


# List of Image Paths
folder_path=r"C:\Users\AMRENDRA\Desktop\photo"
image_paths=[os.path.join(folder_path,f) 
            for f in os.listdir(folder_path)
            if f.endswith(('.jpg','.png','.jpeg'))]

image_size=(700,700)
images=[]
for path in image_paths:
    img=Image.open(path)
    img=img.resize(image_size)
    images.append(img)

# Convert PIL Images into Tkinter Compatible Image
final_images=[]
for img in images:
    photo=ImageTk.PhotoImage(img)
    final_images.append(photo)

# Label widget to keep photo
image_label=tk.Label(root)
image_label.pack(pady=30)

# SlideShow Function
def start_slideshow(index=0):
    if index<len(final_images):
       photo=final_images[index]
       image_label.config(image=photo)
       image_label.image=photo
       root.after(2000,start_slideshow,index+1)
    else:
        print("Slideshow finished!")





#Button
play_button=tk.Button(
    root,
    text="Play the Slideshow",
    font=("Arial",17),
    command=lambda:
    start_slideshow(0)
)

play_button.pack(pady=40)

# Exit Button
exit_button=tk.Button(
    root,
    text="Exit Slide Show",
    font=("Arial",12),
    fg="red",
    command=root.destroy
)
exit_button.pack(pady=10)


root.mainloop()