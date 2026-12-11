# 🔢 NumPy Basics: Numerical Computing with Python

A beginner-friendly collection of **Python scripts** for learning **[NumPy](https://numpy.org/)**, the core library for numerical computing in Python and the foundation of pandas, Matplotlib, scikit-learn, and most of the data science world.

Each script focuses on one topic: **creating arrays**, **built-in array functions**, **math operations**, **boolean filtering**, and **statistics**, with simple real-world examples like class marks and stock returns.

> 🎯 Great for anyone starting out with data science, machine learning, or scientific Python.

---

## 📚 What's Inside

| # | Script | Topic | Key Concepts |
|---|--------|-------|--------------|
| 1 | `main.py` | Array basics | 1D, 2D, and 3D arrays · `ndim`, `shape`, `size`, `dtype` · indexing and slicing |
| 2 | `function_npy.py` | Creating arrays | `zeros()`, `ones()`, `full()`, `arange()`, `reshape()`, `flatten()`, `random.randint()`, `random.rand()` |
| 3 | `math.py` | Math operations | Array and number (`arr + 5`), array and array (`a * b`) element by element |
| 4 | `boolean.py` | Boolean indexing | Filtering with conditions (`arr[arr > 25]`), even numbers, `np.sort()` |
| 5 | `statistical.py` | Statistics & memory | `mean()`, `std()` · real-world examples · `copy()` vs. `view()` |

---

## 🧠 Concepts Covered

| Category | Operations |
|----------|------------|
| 🏗️ **Creating arrays** | `np.array()`, `dtype=float`, `zeros()`, `ones()`, `full()`, `arange()` |
| 📐 **Array properties** | `ndim` (dimensions), `shape`, `size`, `dtype` |
| 🎯 **Indexing & slicing** | `arr[0]`, `arr[-1]`, `arr2d[0, 0]`, `arr[0:4]` |
| 🔄 **Reshaping** | `reshape()`, `flatten()` |
| 🎲 **Random numbers** | `np.random.randint()`, `np.random.rand()` |
| ➕ **Vectorized math** | `+`, `-`, `*`, `/` on whole arrays (no loops!) |
| 🔍 **Boolean filtering** | `arr[arr > 25]`, `arr[arr % 2 == 0]` |
| ↕️ **Sorting** | `np.sort()` |
| 📊 **Statistics** | `np.mean()`, `np.std()` |
| 🧬 **Memory** | `copy()` (independent copy) vs. `view()` (shares data) |

---

## 💡 Highlight: Why Standard Deviation Matters

`statistical.py` shows that **two datasets can have the same average but behave very differently**:

| Dataset | Values | Mean | Std Dev | Meaning |
|---------|--------|------|---------|---------|
| 🎓 Class A | 48, 49, 50, 51, 52 | 50 | ≈ 1.41 | Students performed **consistently** |
| 🎓 Class B | 20, 40, 50, 60, 80 | 50 | ≈ 20.0 | Performance **varies a lot** |
| 📈 Stock P1 | 10, 11, 9, 10, 10 | 10 | ≈ 0.63 | **Stable, low-risk** returns |
| 📈 Stock P2 | 2, 20, -5, 25, 8 | 10 | ≈ 11.1 | **Volatile, high-risk** returns |

---

## 💡 Highlight: `copy()` vs. `view()`

```python
arr1 = np.array([10, 20, 30])

arr2 = arr1.copy()   # independent copy
arr2[0] = 100
# arr1 → [10 20 30]   (unchanged)

arr2 = arr1.view()   # shares the same data
arr2[0] = 300
# arr1 → [300 20 30]  (changed too!)
```

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| [Python](https://www.python.org/) | Programming language |
| [NumPy](https://numpy.org/) | Numerical computing with arrays |

---

## 📁 Project Structure

```
Numpy/
├── main.py             # 1. Array basics, properties, indexing, slicing
├── function_npy.py     # 2. Array creation functions, reshape, random
├── math.py             # 3. Element-by-element math operations
├── boolean.py          # 4. Boolean indexing and sorting
├── statistical.py      # 5. Mean, standard deviation, copy vs. view
└── requirements.txt    # Python dependencies
```

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/Numpy.git
cd Numpy
```

### 2. Create and activate a virtual environment (optional)

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the scripts

Follow the lessons in order:

```bash
python main.py
python function_npy.py
python math.py
python boolean.py
python statistical.py
```

The output is printed in the terminal.

> 🎲 `function_npy.py` uses random numbers, so part of its output is different each time you run it.

---

## ⚡ Why NumPy?

| Python list | NumPy array |
|-------------|-------------|
| `[x * 2 for x in my_list]` | `arr * 2` |
| Slower for large data | Much faster (written in C) |
| Can mix data types | One data type, which is memory-efficient |
| No built-in math functions | `mean()`, `std()`, `sum()`, and many more |

---

## 🔮 What to Learn Next

- **Broadcasting**: math on arrays of different shapes
- **Axis operations**: `np.sum(arr, axis=0)`, `np.mean(arr, axis=1)`
- **Matrix operations**: `np.dot()`, `@`, `np.linalg`
- **Stacking and splitting**: `vstack()`, `hstack()`, `split()`
- **Useful functions**: `np.where()`, `np.unique()`, `np.argmax()`
- Move on to **pandas** and **Matplotlib**, which are both built on NumPy

---

## 🤝 Contributing

Contributions are welcome! Feel free to add new examples or exercises and open a pull request.

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

⭐ If this repo helped you learn NumPy, give it a star!
