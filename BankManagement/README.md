# Banwari Bank Management

A simple Python bank management project with a Streamlit web app, a command-line interface, and Docker support.

## Features

- Create a new bank account
- Deposit money
- Withdraw money
- View account details
- Update name, email, or PIN
- Delete an account
- Save account data in `data.json`

## Project Files

```text
BankManagement/
|-- app.py              # Streamlit web app
|-- main.py             # Bank logic and CLI menu
|-- data.json           # Account data storage
|-- requirements.txt    # Python dependencies
|-- Dockerfile          # Docker image setup
|-- docker-compose.yml  # Docker Compose app runner
|-- .dockerignore
`-- README.md
```

## Run With Docker

Use Docker if your local editor cannot resolve `import streamlit` or you do not want to install dependencies on your machine.

From the `BankManagement` folder, run:

```powershell
docker compose up --build
```

Then open:

```text
http://localhost:8501
```

Stop the app with `Ctrl + C`.

To run it again later:

```powershell
docker compose up
```

## Run With Docker Without Compose

From the `BankManagement` folder, build the image:

```powershell
docker build -t banwari-bank .
```

Run the container:

```powershell
docker run --rm -p 8501:8501 -v ${PWD}/data.json:/app/data.json banwari-bank
```

Then open:

```text
http://localhost:8501
```

## Run Locally Without Docker

From the `python` folder, install dependencies:

```powershell
pip install -r BankManagement/requirements.txt
```

Run the Streamlit app:

```powershell
python -m streamlit run BankManagement/app.py
```

Then open:

```text
http://localhost:8501
```

## Run the CLI Version

From the `python` folder, run:

```powershell
python BankManagement/main.py
```

Follow the menu options in the terminal.

## Data Storage

Account information is stored locally in:

```text
BankManagement/data.json
```

When using Docker Compose, `data.json` is mounted into the container so the data remains on your computer.

This project is for learning purposes, so PINs are stored as plain text in JSON. Do not use this storage style for a real banking application.

## Notes

- Account holders must be at least 18 years old.
- PINs must be exactly 4 digits.
- Deposits must be greater than `0` and smaller than `10000`.
- Withdrawals are allowed only when the account has enough balance.
