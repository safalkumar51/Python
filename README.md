# Python Practice Workspace

This repository is a personal Python learning workspace. It contains practice
scripts, notebooks, datasets, and small projects built while learning core
Python, NumPy, pandas, data visualization, and simple application development.

## What Is Inside

```text
.
|-- BankManagement/          # Bank management mini project
|-- data visualization/      # Matplotlib, Plotly, Seaborn-style practice
|-- numpy/                   # NumPy arrays, indexing, operations, exercises
|-- pandas/                  # Series, DataFrames, joins, grouping, pivots
|-- filehandling.py          # Terminal practice for file/folder operations
|-- .gitignore
`-- README.md
```

## Folder Guides

- [NumPy practice](numpy/README.md)
- [pandas practice](pandas/README.md)
- [Data visualization practice](<data visualization/README.md>)
- [Bank Management project](BankManagement/README.md)

## Learning Areas

- **Core Python:** file handling, folder operations, functions, exceptions, and
  terminal input/output.
- **NumPy:** array creation, indexing, slicing, operations, and exercises.
- **pandas:** Series, DataFrames, missing data, joins/merges, group by,
  aggregation, pivot tables, operations, and feature extraction.
- **Data visualization:** Matplotlib, Plotly/Cufflinks, categorical plots,
  distribution plots, matrix plots, regression plots, and an IPL capstone
  notebook.
- **Mini project:** a simple Bank Management app with CLI, Streamlit UI, JSON
  storage, Docker, and Docker Compose support.

## Getting Started

Clone or open this folder, then create a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install packages as needed. For the Bank Management project:

```powershell
pip install -r BankManagement/requirements.txt
```

For notebook work, install Jupyter and common data packages if they are not
already available in your environment:

```powershell
pip install jupyter numpy pandas matplotlib seaborn plotly cufflinks
```

## Running The Practice Files

Run the file handling practice script from the repository root:

```powershell
python filehandling.py
```

Start Jupyter Notebook for the NumPy, pandas, and visualization notebooks:

```powershell
jupyter notebook
```

Then open one of the practice folders:

- [numpy/](numpy/README.md)
- [pandas/](pandas/README.md)
- [data visualization/](<data visualization/README.md>)

## Bank Management Project

The Bank Management project includes:

- Streamlit web app
- Command-line interface
- Local JSON data storage
- Docker and Docker Compose setup

See [BankManagement/README.md](BankManagement/README.md) for full setup and
usage instructions.

Quick local run:

```powershell
python -m streamlit run BankManagement/app.py
```

Quick Docker run:

```powershell
cd BankManagement
docker compose up --build
```

Then open:

```text
http://localhost:8501
```

## Notes

- This repository is for practice and learning, not production use.
- The Bank Management project stores data locally in `data.json`; it is not a
  real banking system.
- Notebook checkpoint files, virtual environments, caches, logs, and local
  editor files are ignored by Git.
