<div align="center">

# 🧹 CSV Cleaner

### Clean messy CSV files with a single Python script.

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![License](https://img.shields.io/badge/License-Beerware-yellow)
![Status](https://img.shields.io/badge/Status-Active-success)
![Made By](https://img.shields.io/badge/Made%20by-shoykot31-red)

---

A simple yet powerful CSV cleaning utility written in pure Python.

</div>

---

## ✨ Features

- 🗑 Remove duplicate rows
- 🚫 Remove completely empty rows
- ✂ Trim unnecessary whitespace
- 📋 Preserve CSV headers
- ⚙ Optional removal of rows containing missing values
- 📦 No external libraries required
- ⚡ Lightweight and beginner-friendly

---

## 📂 Project Structure

```
.
├── csv cleaner.py
├── input.csv
├── cleaned.csv
└── README.md
```

---

## 🚀 Getting Started

### Clone the repository

```bash
git clone https://github.com/shoykot31/csv-cleaner.git
```

Enter the project folder

```bash
cd csv-cleaner
```

Run the script

```bash
python "csv cleaner.py"
```

---

## 📄 Example

### Before

```csv
Name,Age,City

Alice,25,New York
Bob,30,London
Alice,25,New York
Charlie,,Paris
 David ,40, Tokyo
```

### After

```csv
Name,Age,City
Alice,25,New York
Bob,30,London
Charlie,,Paris
David,40,Tokyo
```

---

## ⚙ Configuration

Inside the script you can choose whether to remove rows containing missing values.

```python
clean_csv(
    input_file="input.csv",
    output_file="cleaned.csv",
    remove_missing=False
)
```

Set

```python
remove_missing=True
```

to discard incomplete rows.

---

## 💡 Why this project?

CSV files collected from forms, spreadsheets, exports, or web scraping often contain duplicate records, blank lines, missing values, and inconsistent formatting.

This script automates the cleaning process with just a few lines of Python.

---

## 🛠 Built With

- Python 3
- csv (Standard Library)

---

## 📈 Future Improvements

- [ ] CLI arguments
- [ ] Logging
- [ ] Remove invalid numeric values
- [ ] Column selection
- [ ] Automatic type detection
- [ ] GUI version
- [ ] Progress bar
- [ ] Pandas support
- [ ] Export statistics report

---

## 🤝 Contributing

Pull requests are welcome.

If you have ideas to improve the project, feel free to fork the repository and submit a PR.

---

## 🍺 License

This project is licensed under the **Beerware License**.

> "If we meet someday and you think this project was useful, you can buy me a beer."

---

<div align="center">

Made with ❤️ and Python

**by [@shoykot31](https://github.com/shoykot31)**

⭐ Star this repository if you found it useful!

</div>
