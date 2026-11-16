# Running the App on a New Laptop & WiFi

Follow these steps to migrate and run the **OmniSafe AI Micro-Finance App** on a different laptop or a new network environment.

## 1. Prerequisites
Ensure the new laptop has the following installed:
- **Node.js** (v18 or later)
- **Python** (v3.11 recommended)
- **Git** (optional, for cloning)
- **Expo Go** app (installed on your physical phone)

## 2. Copy or Clone the Project
Copy or clone the project folder (`RANA_FYP`) to the new laptop.

## 3. Backend Setup
On the new laptop:
1. Open a terminal in the `backend` folder.
2. Create a virtual environment:
   ```powershell
   python -m venv venv
   ```
3. Activate the virtual environment:
   ```powershell
   .\venv\Scripts\activate
   ```
4. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
5. Copy `backend/.env.example` to `backend/.env` and ensure `DATABASE_URL` and `UPLOAD_DIR` are configured.

## 4. Mobile Frontend Setup
On the new laptop:
1. Open a terminal in the `mobile` folder.
2. Install dependencies:
   ```powershell
   npm install
   ```

## 5. Network Configuration (Required for Physical Device)
Since you are on a new Wi-Fi network, your laptop's IPv4 address will change:

1. **Find your new IP**:
   - Open Command Prompt / PowerShell and run: `ipconfig`
   - Look for **IPv4 Address** under your Wireless LAN adapter (e.g., `192.168.10.5`).
2. **Update the App**:
   - Open `mobile/src/services/api.js`.
   - Update `const API_BASE_URL = 'http://<YOUR_NEW_IPV4>:8005';`.

## 6. Running the Application
1. **Start Backend**:
   - In the `backend` terminal (with `venv` active): `python main.py`
2. **Start Mobile**:
   - In the `mobile` terminal: `npm start`
3. **Connect your Phone**:
   - Ensure your Phone and Laptop are on the **same Wi-Fi**.
   - Scan the QR code with the Expo Go app.

## 7. Troubleshooting
- **Firewall**: Allow traffic on port **8005** (backend) and **8081** (Metro) in Windows Firewall.
- **Public/Private Wi-Fi**: Set your Wi-Fi network profile to **Private** in Windows Settings to allow local network communication.
