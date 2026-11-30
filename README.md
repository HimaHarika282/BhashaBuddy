# BhashaBuddy – Multilingual Voice-First Digital Bookkeeping Assistant

BhashaBuddy is a voice-enabled digital bookkeeping assistant designed to simplify daily record management for small shopkeepers. It allows users to record customer credit and payments, retrieve outstanding balances and interact with business records using natural speech.

The goal is to make digital bookkeeping more accessible to shopkeepers who prefer speaking in their own language rather than manually entering every transaction.

## Key Features

- **Multilingual Voice Input:** Accepts spoken commands through the application's voice interface.
- **Speech-to-Text:** Converts voice recordings into text using Sarvam speech recognition.
- **Intelligent Transaction Interpretation:** Extracts customer names, transaction amounts and transaction intent from recognized speech.
- **Credit and Payment Classification:** Distinguishes between credit given to a customer and payments received from a customer.
- **Preview Before Confirmation:** Displays the interpreted transaction for the shopkeeper to review before saving.
- **Customer Ledger:** Maintains customer outstanding balances and transaction records.
- **Natural-Language Queries:** Allows users to ask questions about customer balances.
- **Business Record Management:** Provides an interface for managing the bookkeeping information supported by the application.

## Example Voice Commands

| Voice command | Expected interpretation |
|---|---|
| Ramesh gave me ₹500 | Payment received – ₹500 |
| I gave Ramesh ₹200 on credit | Credit given – ₹200 |
| How much does Ramesh owe? | Retrieve Ramesh's outstanding balance |

## How It Works

1. The shopkeeper starts voice recording.
2. The application captures audio through the browser.
3. The audio is sent to the Flask backend.
4. Speech recognition converts the audio into text.
5. The transaction interpreter identifies the customer, amount and transaction type.
6. A transaction preview is displayed.
7. The shopkeeper confirms the transaction.
8. The confirmed transaction is saved and the customer ledger is updated.

**Important:** Transactions are reviewed before being committed, helping prevent incorrect financial entries.

## Bookkeeping Logic

The application follows the basic customer-ledger relationship:

**Outstanding Balance = Credit Given − Payments Received**

- Credit given increases the customer's outstanding balance.
- Payment received decreases the customer's outstanding balance.

Correctly identifying the direction of a transaction is essential for maintaining accurate records.

## Technology Stack

- **Frontend:** React
- **Backend:** Python, Flask
- **Speech Recognition:** Sarvam AI
- **Audio Capture:** Browser MediaRecorder API
- **Communication:** HTTP API requests between frontend and backend

Refer to the source code and dependency files for the exact versions and additional libraries used in the final implementation.

## Project Structure

The application is organized into frontend and backend components.

```text
BhashaBuddy/
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
├── backend/
│   ├── application files
│   ├── requirements.txt
│   └── .env
│
├── README.md
└── ...
```

*Update this tree to match the actual folder and file names in your repository.*

## Setup and Installation

### Prerequisites

- Python 3.x
- Node.js and npm
- Sarvam AI API key

### 1. Clone the repository

```bash
git clone <[YOUR_GITHUB_REPOSITORY_URL](https://github.com/Pradhyumna2007/BhashaBuddy)>
cd BhashaBuddy
```

### 2. Configure the backend

Open the backend directory:

```bash
cd backend
```

Install the Python dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file and add the Sarvam API key using the environment variable name expected by the backend source code.

```env
YOUR_SARVAM_API_KEY_VARIABLE=your_api_key
```

Start the Flask backend using the entry-point file configured in the project.

### 3. Configure the frontend

Open another terminal and navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

Open the local URL displayed by the frontend development server.

*Use the actual directory names, backend entry point and environment-variable name from your repository when following these instructions.*

## Security Notes

- Never commit API keys or secret credentials.
- Keep `.env` files out of version control.
- Provide a `.env.example` file with placeholder values.
- Do not expose private customer or financial information in screenshots or demo recordings.

## Future Enhancements

- UPI and payment gateway integration.
- Improved support for more Indian languages and regional dialects.
- Advanced inventory management with barcode scanning and stock alerts.
- AI-powered sales and business analytics.
- Automated customer payment reminders through SMS or WhatsApp.
- Secure cloud backup and multi-device synchronization.
- Offline bookkeeping capabilities.

These are proposed future enhancements and are not claimed as completed features.

## Project Demonstration

**YouTube Demo:** [Add your YouTube video link here]

The demonstration covers the application dashboard, voice-based transaction entry, payment and credit classification, transaction confirmation and customer balance queries.

## Conclusion

BhashaBuddy aims to make bookkeeping simpler and more accessible for small shopkeepers by combining multilingual voice interaction with digital customer-ledger management. It focuses on reducing manual effort while keeping the shopkeeper in control of every financial transaction.

---

**BhashaBuddy – Making Everyday Bookkeeping More Conversational.**
