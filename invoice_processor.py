import os 
import shutil
import pandas as pd
import smtplib
import datetime

# Setup
raw_folder = "Invoices_Raw"
processed_folder = "Invoices_Processed"
master_file = "Master_Report.csv"

# Credentials
SENDER_EMAIL = "YOUR_EMAIL_HERE"
SENDER_PASSWORD = "YOUR_APP_PASSWORD_HERE" # Spaces hata bhi sakte hain
RECEIVER_EMAIL = "YOUR_EMAIL_HERE"  # can be same 

# PHASE 1: PRE-CHECKS

# A. Master File Check (Header logic)
if not os.path.exists(master_file):
    with open(master_file, 'w') as f:
        f.write("Filename,Total_Amount,Timestamp\n")
    print("Created new Master Report file.")

# B. Raw Folder Check (Source) - Important!
if not os.path.exists(raw_folder):
    print(f"Error: '{raw_folder}' folder missing!")
    print("Tip: Folder banayein aur usme CSV files dalein.")
    exit()

# C. Processed Folder Check (Destination)
if not os.path.exists(processed_folder):
    os.makedirs(processed_folder)
    print(f"Created processed folder: {processed_folder}")

grand_total = 0 
files = os.listdir(raw_folder)

print(f"Found {len(files)} files in raw folder...")

#PHASE 2: THE PROCESSING LOOP
for filename in files:

    # Safety Check
    if filename.endswith(".csv"):
        try:
            # A. Setup Paths
            full_path = os.path.join(raw_folder, filename)
            ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            # B. Read Data
            current_data = pd.read_csv(full_path)      # Sahi file padho
            
            # 3. Calculation
            if 'Amount' in current_data.columns:
                file_total = current_data['Amount'].sum()
                grand_total += file_total
                
                # D. Update Master Report
                with open(master_file, 'a') as f:
                    f.write(f"{filename},{file_total},{ts}\n")
                
                # E. Move File
                shutil.move(full_path, processed_folder)
                print(f"Processed: {filename} | Total: {file_total}")
            
            else:
                print(f"Warning: 'Amount' column not found in {filename}")
        
        except Exception as e :
            print(f"Error processing {filename}: {e}")

    else:
        print(f"Skipping non-CSV file: {filename}")

# PHASE 3: REPORTING
print(f"All files processed. Grand Total: {grand_total}")

# Email Logic
if grand_total > 0:
    subject = "Daily Invoice Report"
    body = f"Boss, processed all files. Total Revenue: {str(grand_total)}" 
    email_content = f"Subject: {subject}\n\n{body}"

    try :
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.sendmail(SENDER_EMAIL, RECEIVER_EMAIL, email_content) 
        server.quit()
    except Exception as e:
        print(f"Error: {e}")
else:
    print("No data processed, skipping email.")
    