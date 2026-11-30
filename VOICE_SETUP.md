# BhashaBuddy voice setup

## Enable automatic Telugu/Hindi/English detection

1. Create a Sarvam AI API key from https://dashboard.sarvam.ai/ .
2. In the same folder as `docker-compose.yml`, create a file named `.env`.
3. Add this line (replace the placeholder with your key):

   `SARVAM_API_KEY=your_actual_key`

4. Run `docker compose up --build`.
5. Open `http://localhost:5173`, allow microphone access, click Start speaking, speak naturally, then click Stop.

The browser records until Stop is pressed (with a 28-second safety cap). The backend sends the audio to Sarvam Saaras v4 with automatic language detection and transcribes in the spoken language. The dashboard language only controls the UI and spoken replies. The API key is read by Flask from the backend environment and is not exposed to the frontend.

For reliable Telugu and other Indian-language recognition, configure a valid `SARVAM_API_KEY`. Without it, the app falls back to local Faster-Whisper medium; this is slower on CPU and may still be less accurate for Telugu.

**Important:** This uses Sarvam's hosted speech service, so audio is sent to Sarvam for transcription and requires internet access and an API account/available credits. Always review the transaction preview before confirming; speech recognition and transaction interpretation can make mistakes.
