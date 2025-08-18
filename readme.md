# Tree Classification with TensorFlow Lite

This project aims to train a `.tflite` model for tree species classification using images. The dataset contains **38 classes** and approximately **970 images**.

---

## 📊 Example Data

Sample from the loaded Excel file:

| tree_details_id | tree_name   |
|-----------------|-------------|
| 517938          | Saptaparni  |
| 517939          | Nilgiri     |
| 517940          | Pimpal      |
| 517941          | Sitaphal    |
| 517942          | Tuti        |

---

## 🗂️ Data Sorting

Images are sorted by tree name and saved in the following structure:

```
sorted_trees/
├── Saptaparni/
│   ├── 517938_site.jpg
│   └── 517938_tree.jpg
├── Nilgiri/
│   ├── 517939_site.jpg
│   └── 517939_tree.jpg
...
```

**Example mapping:**

- `downloaded_images\517938\site.jpg` → `Saptaparni` → `sorted_trees\Saptaparni\517938_site.jpg`
- `downloaded_images\517939\tree.jpg` → `Nilgiri` → `sorted_trees\Nilgiri\517939_tree.jpg`

---

## 🛠️ Setup & Installation

### Core Libraries

- `tensorflow`
- `tensorflow-addons`
- `tflite-model-maker`

### Version Setup

If `pip install -r requirements.txt` does not work, run the following commands to set up your environment:

```
pip install --upgrade pip setuptools wheel
pip install numpy==1.23.5
pip install tensorflow==2.12.0
pip install tensorflow-addons==0.21.0
pip install pyyaml==5.4.1
pip install tf-models-official==2.12.0
pip install tflite-model-maker==0.4.2
pip install opencv-python Pillow matplotlib pandas scikit-learn
```

---

## 🧩 Model Compatibility Analysis

These modules set up has frequent version and build conflicts, so it is important to ensure compatibility between Python and the required libraries.

- **Python Version:**  
  The recommended version for this setup is **Python 3.9**.  
  Other versions may cause installation errors or incompatibility with TensorFlow Lite Model Maker and related packages.

- **Common Issues:**  
  - Installation failures due to mismatched package versions.
  - Build errors if using Python versions above or below 3.9.
  - Some packages may not support the latest Python releases.

**Tip:**  
Before installing, verify your Python version:

```
python --version
```

If needed, install Python 3.9 from [python.org](https://www.python.org/downloads/release/python-390/).

---

## 🚀 Getting Started

1. **Prepare your dataset** in the `sorted_trees/` folder as shown above.
2. **Ensure you are using Python 3.9.**
3. **Install dependencies** using the commands above.
4. **Train your model** using TensorFlow Lite Model Maker.

---

## 📁 Project Structure

```
download_dataset/
├── dataset/                # train,test,validate splits
├── downloaded_images/      # Original images
├── notebooks/              # Jupyter notebooks for experiments and analysis
├── sorted_trees/           # Images sorted by tree name into folders
├── .gitignore
├── data_preprocessing.py   # Script for preprocessing image data
├── data_sort.py            # Script for sorting images into folders by class
├── dl_dataset.py           # Script for downloading the dataset
├── readme.md               # Project documentation (this file)
├── requirements.txt        # Python dependencies
├── sort_tree.xlsx          # Excel file mapping tree details
├── train_tflite.py         # Main training script for .tflite model
```

**Note:**  
- The `unused/` folder contains tree classes with too few images to be included in training.  
- All training and evaluation are performed using images in `sorted_trees/`.

---

## 🤖 Model Training

This project leverages [TensorFlow Lite Model Maker](https://www.tensorflow.org/lite/models/modify/model_maker) for efficient training and deployment on edge devices.
    

