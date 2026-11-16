# Mobile App Setup Guide (Expo & React Native)

The mobile client in `mobile/` is built with **Expo SDK 54** and **React Native 0.81.5**.

---

## Option A: Run Quickly with Expo Go (Recommended)

1. **Install dependencies:**
   ```powershell
   cd mobile
   npm install
   ```

2. **Configure the Backend URL:**
   - Open `mobile/src/services/api.js`.
   - Update `API_BASE_URL`:
     - Physical phone on the same Wi-Fi: `http://<YOUR_LAPTOP_IPV4>:8005`
     - Android emulator: `http://10.0.2.2:8005`
     - iOS simulator: `http://localhost:8005`

3. **Start the backend first (port `8005`):**
   ```powershell
   cd backend
   .\venv\Scripts\activate
   python main.py
   ```

4. **Start the Expo development server:**
   ```powershell
   cd mobile
   npm start
   ```

5. **Open on your device:**
   - Install **Expo Go** from Google Play Store or Apple App Store.
   - Ensure your phone and laptop are on the **same Wi-Fi network** and scan the QR code.

---

## Option B: Run on Local Android Emulator

### Prerequisites
1. Install **Android Studio** with **Android SDK**, **Android SDK Platform-Tools**, and **Android Virtual Device (AVD)**.
2. Set `ANDROID_HOME` (e.g., `C:\Users\<YOUR_USERNAME>\AppData\Local\Android\Sdk`) and add `%ANDROID_HOME%\platform-tools` and `%ANDROID_HOME%\emulator` to `Path`.
3. Verify ADB in a new terminal:
   ```powershell
   adb version
   ```
4. Set `API_BASE_URL = 'http://10.0.2.2:8005'` in `mobile/src/services/api.js`.

### Launch
```powershell
cd mobile
npm run android
```

---

## Troubleshooting

- **Network error / timeout from phone**:
  - Confirm `backend/main.py` is running on port `8005` (`http://0.0.0.0:8005`).
  - Verify `API_BASE_URL` in `mobile/src/services/api.js` matches `ipconfig` IPv4.
  - Allow inbound TCP port `8005` (and `8081` for Metro) in Windows Firewall and set Wi-Fi profile to Private.
- **Camera permission denied**: Enable camera access for Expo Go / MicroFinanceApp in device settings.
- **Metro bundler cache issues**: Run `npx expo start -c`.
- **Quick backend check without mobile**: Open `http://127.0.0.1:8005/docs` in your browser.
