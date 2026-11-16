# OmniSafe — AI-Powered Micro-Finance Mobile Application

A secure mobile payment and money transfer application (inspired by Easypaisa / JazzCash) with **AI-powered biometric & anti-coercion security** using facial recognition, hand-gesture liveness verification, and emotion detection to prevent fraudulent or coerced transactions.

## 🚀 Implemented Features

### 1. Authentication & Onboarding
- **User Registration (`SignupScreen`)** with client and server-side validation:
  - Full Name, Father's Name, Date of Birth (18+ validation)
  - Email (format & uniqueness check)
  - CNIC (13 digits, uniqueness check — one account per CNIC)
  - Phone Number (11 digits, uniqueness enforced in DB)
  - Username (3–50 chars, uniqueness check) & Password (8+ chars with letters and digits, hashed with `pbkdf2_sha256`)
  - **Live Face Image Capture** via `expo-camera`
  - **Gesture Liveness Verification** (`GestureLivenessScreen`) powered by MediaPipe Hand Landmarker (`thumbs_up`, `peace`, `open_palm`, `one_finger`, `ok`)
- **Secure Login (`LoginScreen`)** with JWT authentication (`access_token` stored in `AsyncStorage`) and error popups.

### 2. Core Financial Features
- **Dashboard (`DashboardScreen`)**: Displays user greeting, current wallet balance (initial balance Rs. 1,000), quick actions, pull-to-refresh, and recent transactions. *(Note: The "Scan QR" quick action button is currently a UI placeholder.)*
- **Money Transfer (`SendMoneyScreen`)**: Send money using the recipient's 11-digit phone number with balance and self-transfer checks.
- **Bill Payment (`BillPaymentScreen`)**: Pay utility bills using a 13-digit PSID with balance validation and confirmation popups.
- **Transaction History (`TransactionHistoryScreen`)**: View full history of `transfer_sent`, `transfer_received`, and `bill_payment` records.
- **Transfer Receipt (`TransferReceiptScreen`)**: Animated receipt showing reference ID, recipient details, timestamp, shareable summary, and top AI emotion scores from the verification step.

### 3. AI Security & Anti-Coercion Pipeline
- **Facial Recognition (`DeepFace` + `ArcFace` + `ChromaDB`)**:
  - During signup, face embeddings are extracted via ArcFace and stored in ChromaDB (`backend/chroma_db`) keyed by CNIC.
  - Before executing a money transfer, `POST /api/billing/verify-transaction` verifies the live selfie against the stored embedding (`THRESHOLD = 0.60`).
- **Emotion / Duress Detection (`DeepFace`)**:
  - Analyzes facial expressions during transaction verification and **blocks the transaction (HTTP 403)** if coercion or distress is detected (`fear` or `angry` dominant or `> 15%`, or `sad > 70%`).
- **Liveness Detection**:
  - **Active Gesture Challenge** (`POST /api/auth/detect-gesture` via `backend/services/gesture_service.py` + `hand_landmarker.task`).
  - **PPG Bio-Signature Endpoint** (`POST /api/auth/verify-liveness` & `PPGLivenessScreen.js` — implemented as an alternative module, not wired in the active `App.js` navigator).

## 🛠️ Technology Stack

### Backend
- **FastAPI** & **Uvicorn** — REST API framework
- **SQLAlchemy** + **SQLite** (`backend/microfinance.db`) — Relational database with foreign-key enforcement
- **DeepFace (ArcFace & Emotion)**, **OpenCV**, **MediaPipe** — Facial recognition, emotion analysis, and hand gesture liveness
- **ChromaDB** — Persistent vector database for face embeddings
- **Python-JOSE (JWT)** & **Passlib (`pbkdf2_sha256`)** — Authentication and password hashing

### Mobile Frontend
- **React Native (0.81.5)** with **Expo SDK 54**
- **React Navigation (Stack)** — Screen navigation
- **Expo Camera**, **Expo File System**, **Expo Linear Gradient** — Camera capture, base64 encoding, and UI styling
- **Axios** & **AsyncStorage** — API client and token persistence

## 📋 Prerequisites

- **Python 3.11** (recommended for TensorFlow / DeepFace / MediaPipe compatibility)
- **Node.js 18+** & **npm**
- **Expo Go** on a physical Android/iOS device (or Android Studio / Xcode emulator)

## 🔧 Setup Instructions

### Backend Setup

1. **Navigate to the `backend` directory:**
   ```bash
   cd backend
   ```

2. **Create and activate a virtual environment:**
   ```powershell
   python -m venv venv
   .\venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   - Copy `.env.example` to `.env` (`DATABASE_URL`, `SECRET_KEY`, `ALGORITHM`, `ACCESS_TOKEN_EXPIRE_MINUTES`, `UPLOAD_DIR`).

5. **Run the server:**
   ```bash
   python main.py
   ```
   Or with Uvicorn:
   ```bash
   uvicorn main:app --host 0.0.0.0 --port 8005 --reload
   ```
   - API Base URL: `http://localhost:8005`
   - Swagger Docs: `http://localhost:8005/docs`

### Mobile Frontend Setup

1. **Navigate to the `mobile` directory:**
   ```bash
   cd mobile
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Update API URL:**
   - Open `mobile/src/services/api.js` and update `API_BASE_URL`:
     - Physical device (same Wi-Fi): `http://<YOUR_LOCAL_IPV4>:8005`
     - Android emulator: `http://10.0.2.2:8005`
     - iOS simulator: `http://localhost:8005`

4. **Run the app:**
   ```bash
   npm start
   ```
   Scan the QR code with **Expo Go**, or run `npm run android` / `npm run ios`.

## 📱 App Screens

| Screen | File | Purpose |
| :--- | :--- | :--- |
| Welcome | `mobile/src/screens/WelcomeScreen.js` | Entry screen with Login & Create Account |
| Login | `mobile/src/screens/LoginScreen.js` | Username/password authentication |
| Signup | `mobile/src/screens/SignupScreen.js` | Registration, face capture, and gesture liveness trigger |
| Gesture Liveness | `mobile/src/screens/GestureLivenessScreen.js` | 2-step random hand gesture challenge |
| Dashboard | `mobile/src/screens/DashboardScreen.js` | Balance card, quick actions, recent transactions |
| Send Money | `mobile/src/screens/SendMoneyScreen.js` | Recipient phone & amount + face/emotion verification |
| Transfer Receipt | `mobile/src/screens/TransferReceiptScreen.js` | Receipt summary, share option, and AI emotion scores |
| Pay Bills | `mobile/src/screens/BillPaymentScreen.js` | 13-digit PSID utility bill payment |
| History | `mobile/src/screens/TransactionHistoryScreen.js` | Full transaction list |
| PPG Liveness *(Unused)* | `mobile/src/screens/PPGLivenessScreen.js` | Experimental finger-pulse liveness screen |

## 📊 Database Schema

### `users` Table
| Field | Type | Constraints |
| :--- | :--- | :--- |
| `id` | Integer | Primary Key |
| `name` | String | Not Null |
| `father_name` | String | Not Null |
| `date_of_birth` | Date | Not Null |
| `email` | String | Unique, Not Null |
| `cnic` | String(13) | Unique, Not Null |
| `phone_number` | String(11) | Unique, Not Null |
| `username` | String | Unique, Not Null |
| `password_hash` | String | Not Null |
| `face_image_path` | String | Nullable |
| `balance` | Float | Default: `1000.0`, Not Null |
| `created_at` | DateTime | Auto |
| `updated_at` | DateTime | Auto |

### `transactions` Table
| Field | Type | Constraints |
| :--- | :--- | :--- |
| `id` | Integer | Primary Key |
| `user_id` | Integer | Foreign Key → `users.id`, Not Null |
| `type` | String | Not Null (`transfer_sent`, `transfer_received`, `bill_payment`) |
| `amount` | Float | Not Null |
| `psid` | String(13) | Nullable (set for bill payments) |
| `description` | String | Nullable |
| `created_at` | DateTime | Auto |

## 📝 API Endpoints

- `GET /` — API metadata
- `GET /api/health` — Health check
- `POST /api/auth/signup` — Register user, save face image, generate ArcFace embedding in ChromaDB
- `POST /api/auth/login` — Authenticate and return JWT bearer token
- `GET /api/auth/me` — Get current authenticated user profile & balance
- `POST /api/auth/detect-gesture` — Detect hand gesture in frame (`thumbs_up`, `peace`, `open_palm`, `one_finger`, `ok`)
- `POST /api/auth/verify-liveness` — Analyze frame sequence for PPG liveness
- `POST /api/billing/verify-transaction` — Verify face identity (ArcFace) and emotion safety (DeepFace)
- `POST /api/billing/send-money` — Transfer funds by `recipient_phone`
- `POST /api/billing/pay-bill` — Pay utility bill by 13-digit `psid`
- `GET /api/billing/transactions` — List authenticated user's transactions

## 🧪 Demo Account

- **Username**: `ahsan`
- **Password**: `Password123`

## 📄 License

This project is for educational purposes.
