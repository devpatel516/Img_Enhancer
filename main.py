import cv2
import numpy as np
from skimage.exposure import match_histograms
import matplotlib.pyplot as plt
import customtkinter as ctk
from tkinter import filedialog, messagebox
import datetime

src_path = ""
ref_path = ""
enhanced = None  

def save_image():
    global enhanced
    if enhanced is None:
        messagebox.showwarning("Warning", "No image available!")
        return
    save_path = filedialog.asksaveasfilename(defaultextension=".png",
                                             filetypes=[("PNG files", "*.png"), ("JPEG files", "*.jpg")])
    if save_path:
        cv2.imwrite(save_path, enhanced)
        messagebox.showinfo("Saved", f"Enhanced image saved at:\n{save_path}")

def select_source_image():
    global src_path
    src_path = filedialog.askopenfilename(title="Select Source Image", 
                                          filetypes=[("Image Files", "*.jpg *.png *.jpeg")])
    if src_path:
        messagebox.showinfo("Image Selected", f"Source Image Loaded:\n{src_path}")

def select_reference_image():
    global ref_path
    ref_path = filedialog.askopenfilename(title="Select Reference Image", 
                                          filetypes=[("Image Files", "*.jpg *.png *.jpeg")])
    if ref_path:
        messagebox.showinfo("Image Selected", f"Reference Image Loaded:\n{ref_path}")

def enhance_image(method):
    global enhanced

    if not src_path:
        messagebox.showerror("Error", "Please select a source image")
        return
    
    src = cv2.imread(src_path)
    if src is None:
        messagebox.showerror("Error", "Could not read source image.")
        return
    
    if method == "equalization":
        ycrcb = cv2.cvtColor(src, cv2.COLOR_BGR2YCrCb)
        y, cr, cb = cv2.split(ycrcb)
        y_eq = cv2.equalizeHist(y)
        ycrcb_eq = cv2.merge((y_eq, cr, cb))
        enhanced = cv2.cvtColor(ycrcb_eq, cv2.COLOR_YCrCb2BGR)
        title = "Histogram Equalized"
    
    elif method == "matching":
        if not ref_path:
            messagebox.showerror("Error", "Please select a reference image first!")
            return
        
        ref = cv2.imread(ref_path)
        if ref is None:
            messagebox.showerror("Error", "Could not read reference image.")
            return

        src_ycrcb = cv2.cvtColor(src, cv2.COLOR_BGR2YCrCb)
        ref_ycrcb = cv2.cvtColor(ref, cv2.COLOR_BGR2YCrCb)

        src_y, src_cr, src_cb = cv2.split(src_ycrcb)
        ref_y, _, _ = cv2.split(ref_ycrcb)

        matched_y = match_histograms(src_y, ref_y, channel_axis=None)

        matched_ycrcb = cv2.merge((matched_y.astype('uint8'), src_cr, src_cb))
        enhanced = cv2.cvtColor(matched_ycrcb, cv2.COLOR_YCrCb2BGR)
        title = "Histogram Matched"
    
    plt.figure(figsize=(10, 5))
    plt.subplot(1, 2, 1)
    plt.imshow(cv2.cvtColor(src, cv2.COLOR_BGR2RGB))
    plt.title("Original")
    plt.axis("off")

    plt.subplot(1, 2, 2)
    plt.imshow(cv2.cvtColor(enhanced, cv2.COLOR_BGR2RGB))
    plt.title(title)
    plt.axis("off")

    plt.show()

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

root = ctk.CTk()
root.title("Image Enhancement Tool")
root.geometry("500x400")

title_label = ctk.CTkLabel(root, text="Image Enhancement", font=("Arial Rounded MT Bold", 22))
title_label.pack(pady=20)

btn1 = ctk.CTkButton(root, text="📂 Select Source Image", command=select_source_image, width=300, height=40, corner_radius=20)
btn1.pack(pady=10)

btn2 = ctk.CTkButton(root, text="📂 Select Reference Image (for Matching)", command=select_reference_image, width=300, height=40, corner_radius=20)
btn2.pack(pady=10)

btn3 = ctk.CTkButton(root, text="Enhance using Histogram Equalization", command=lambda: enhance_image("equalization"), width=300, height=40, corner_radius=20)
btn3.pack(pady=10)

btn4 = ctk.CTkButton(root, text="Enhance using Histogram Matching", command=lambda: enhance_image("matching"), width=300, height=40, corner_radius=20)
btn4.pack(pady=10)

btn5 = ctk.CTkButton(root, text="💾 Save Enhanced Image", command=save_image, width=300, height=40, corner_radius=20)
btn5.pack(pady=10)

year = datetime.datetime.now().year
footer = ctk.CTkLabel(root, text=f"© {year} Dev Patel. All Rights Reserved.", font=("Arial", 10, "italic"))
footer.pack(side="bottom", pady=15)

root.mainloop()
