# 🎨 Image Enhancement Tool

A professional, interactive Graphical User Interface (GUI) application built in Python for enhancing images. The application offers contrast adjustment and tonal matching techniques, including **Histogram Equalization** and **Histogram Matching**, displaying side-by-side comparisons of the original and enhanced results.

---

## ✨ Features

- **Modern GUI Design**: Styled using `customtkinter` with a dark-mode theme and rounded corner components.
- **Histogram Equalization**: Enhances the global contrast of an image by adjusting the intensity histogram (performed on the Luminance channel in YCrCb space to preserve color).
- **Histogram Matching**: Modifies the luminance of a source image to match the histogram profile of a reference image.
- **Side-by-Side Visualization**: Uses `matplotlib` to present high-quality interactive comparisons between original and enhanced images.
- **Image Saving**: Easily save enhanced images to your local disk in various formats (PNG, JPG, JPEG).

---

## 🛠️ Technologies Used

- **[Python](https://www.python.org/)** (v3.8+)
- **[CustomTkinter](https://github.com/TomSchimansky/CustomTkinter)** - Modern dark-theme GUI widgets.
- **[OpenCV](https://opencv.org/)** (`opencv-python`) - Image decoding, writing, and color space conversions.
- **[Scikit-Image](https://scikit-image.org/)** (`scikit-image`) - Computational algorithms (e.g., histogram matching).
- **[Matplotlib](https://matplotlib.org/)** - Interactive plotting and visualization.
- **[NumPy](https://numpy.org/)** - Efficient multi-dimensional array operations.

---

## 🚀 Setup and Installation

Follow these steps to configure and run the application locally:

### 1. Prerequisites
Ensure you have Python installed (version 3.8 or higher is recommended). You can verify your installation by running:
```bash
python --version
```

### 2. Set Up a Virtual Environment (Recommended)
Creating a virtual environment ensures dependencies don't conflict with other Python projects on your machine.

**On Windows:**
```powershell
# Create the virtual environment
python -m venv .venv

# Activate the virtual environment
.venv\Scripts\Activate.ps1
```
*(If you are using Command Prompt instead of PowerShell, activate with `.venv\Scripts\activate.bat`)*

**On macOS/Linux:**
```bash
# Create the virtual environment
python3 -m venv .venv

# Activate the virtual environment
source .venv/bin/activate
```

### 3. Install Dependencies
Install all the required Python libraries using the included `requirements.txt` file:
```bash
pip install -r requirements.txt
```

---

## 🎮 How to Run

With your virtual environment activated, launch the application by running:
```bash
python main.py
```

---

## 📖 Usage Guide

1. **Load Source Image**: Click on **Select Source Image** to select the image you want to enhance.
2. **Load Reference Image (For Matching)**: If you plan to use Histogram Matching, click on **Select Reference Image** to choose an image whose colors/contrast profile you want to copy.
3. **Run Enhancement**:
   - Click **Enhance using Histogram Equalization** to globally enhance contrast.
   - Click **Enhance using Histogram Matching** to apply the reference image's color profile to your source image.
4. **View Comparison**: A Matplotlib window will automatically pop up showing the comparison side-by-side. Close this window to return to the application interface.
5. **Save Output**: Click **Save Enhanced Image** to export and save your enhanced image to your computer.

---

## 📝 License & Credits

Developed by **Dev Patel**. 

Feel free to open issues or contribute to improve the enhancement algorithms!
