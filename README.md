# Market Pulse Tracker
[![Python Tests](https://github.com/Milanvenkateshbawu/market-pulse-tracker/actions/workflows/ci.yml/badge.svg)](https://github.com/Milanvenkateshbawu/market-pulse-tracker/actions/workflows/ci.yml)

A lightweight Python REST API and CLI for tracking live crypto prices and managing target price alerts using **FastAPI**, **Typer**, **HTTPX**, and **SQLite**.

## Features
- **Live Price Lookup:** Fetch real-time USD prices via CoinGecko API (`/price/{coin_id}`).
- **Price Alerts Storage:** Create and view price alerts stored locally in SQLite (`/alerts`).
- **Command-Line Interface:** Query live prices directly from your terminal using Typer.
- **Automated Tests:** Included `pytest` test suite.

## Setup & Usage

1. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the REST API:**
   ```bash
   uvicorn app.main:app --reload
   ```
   Open `http://127.0.0.1:8000/docs` in your browser to test the interactive API.

4. **Run the CLI:**
   ```bash
   python -m app.cli price bitcoin
   ```

5. **Run Tests:**
   ```bash
   pytest
   ```
