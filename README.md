# 💰 Automated Invoice Processor

A Python automation script designed to streamline the accounting process. It scans for raw invoice files, processes the data, generates a master report, organizes files, and sends a summary email to stakeholders.

## 🚀 Features

- **Auto-Discovery:** Automatically detects CSV invoice files in a specific folder.
- **Data Processing:** Calculates totals from individual invoices using `pandas`.
- **Master Reporting:** Updates a central `Master_Report.csv` with timestamps and totals.
- **File Organization:** Moves processed files from `Raw` to `Processed` folders to prevent duplication.
- **Email Alerts:** Sends an automated email summary via SMTP (Gmail) after completion.

## 🛠️ Prerequisites

- Python 3.x
- A Gmail account with an **App Password** (for email functionality).

## 📦 Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/shubham-s-dev/Automated-Invoice-Processor.git

2. **Install dependencies:**
    ```bash
    pip install -r requirements.txt

3. **Configuration:**

Before running, open invoice_processor.py and update these variables with your credentials:
SENDER_EMAIL = "your_email@gmail.com"
SENDER_PASSWORD = "your_app_password" 
RECEIVER_EMAIL = "boss_email@gmail.com"

4. **How to Run:** 
Create a folder named Invoices_Raw in the project directory.

Place your .csv invoice files inside it (Make sure they have an 'Amount' column).

Run the script:
    ```bash
    python invoice_processor.py
    The script will generate Master_Report.csv and automatically move completed files to the Invoices_Processed folder.



