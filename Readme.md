# Network Security Scanner with Streamlit UI

This project implements a network vulnerability scanner using Nmap for the scanning engine and Streamlit for the user interface. It uses a client-server architecture to bypass cloud platform restrictions on network scanning.

## Prerequisites

1.  **Python 3.8+**
2.  **Nmap:** You MUST install the Nmap tool on the machine that will run the backend.
    * **On Debian/Ubuntu:** `sudo apt-get update && sudo apt-get install nmap`
    * **On macOS:** `brew install nmap`
    * **On Windows:** Download from the [official Nmap website](https://nmap.org/download.html).

## Setup & Running

Follow these steps to get the application running.

### 1. Set Up the Backend

The backend performs the actual Nmap scan.

```bash
# Navigate to the backend directory
cd backend/

# (Optional but recommended) Create and activate a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`

# Install dependencies
pip install -r requirements.txt

# Run the backend server
python backend_scanner.py