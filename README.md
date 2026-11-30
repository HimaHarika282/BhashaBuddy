# BhashaBuddy — Digital Munim for Kirana Stores

A voice-first shop assistant prototype for English, Hindi and Telugu. It includes customer khata, transaction history, shop profile, product stock and a restocking list.

## Run

1. Install and start Docker Desktop (Linux/WSL2 engine).
2. Open PowerShell in the folder containing `docker-compose.yml`.
3. Run:

```powershell
docker compose up --build
```

4. Open http://localhost:5173

The first backend build downloads Python dependencies. The first voice request downloads the Faster-Whisper `small` model, so allow extra time and keep internet access available. Text-to-speech uses gTTS and also requires backend internet access.

## Main features

- English, Hindi and Telugu dashboard language selection.
- Voice transcription with Whisper automatic language detection; the dashboard language does not force the spoken language.
- Spoken account-balance questions route to the khata query endpoint.
- Existing customer-name matching supports Unicode and common Telugu/Devanagari transliterations while preserving the saved account name.
- Transaction preview and explicit confirmation before ledger changes.
- Transaction history with filters for credit, payments and expenses.
- Shop profile fields: shop name, owner, phone, address and business type.
- Product inventory with current quantity, unit, purchase/selling price and minimum stock.
- Restocking list. Marking an item as bought adds its quantity to the product's stock.
- Voice/text restocking intent such as “I need to buy maida”, “మైదా కొనాలి”, or “मुझे मैदा खरीदना है” is previewed and saved to the purchase list.

## Data and accounting rules

SQLite data is persisted in the `bhasha_data` Docker volume. Whisper model files are cached in `whisper_cache`.

- CREDIT increases the customer's outstanding balance.
- PAYMENT decreases the customer's outstanding balance.
- EXPENSE is a shop outflow and does not alter customer balances.
- RESTOCK adds an item to the purchase list; it is not a customer transaction.
- A voice transaction is not committed until the user confirms the preview.

## Useful commands

```powershell
# Stop the app
 docker compose down

# Rebuild after source changes
 docker compose up --build

# View backend logs
 docker compose logs -f backend

# View frontend logs
 docker compose logs -f frontend
```

To clear all local demo data, remove the `bhasha_data` Docker volume explicitly. This deletes saved shop, customer, transaction and inventory data.

## Limitations to test before a live demo

- Whisper's multilingual accuracy varies with microphone quality, accent, noise and code-switching. Always review the transcript and transaction preview.
- Telugu/Hindi name matching uses script transliteration and is not a universal phonetic name resolver. Verify the matched customer before confirming a transaction.
- The restocking voice parser is a prototype and supports only a limited set of phrases. If a phrase is not understood, add the item using the Inventory form.
- Speech generation requires internet access. gTTS availability and pronunciation can vary by name and language.
