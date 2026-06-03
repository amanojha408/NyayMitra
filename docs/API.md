# NyayMitra API Documentation

## Base URL
```
http://localhost:8000/api/v1
```

## Authentication
All endpoints use JWT token authentication (future implementation).

## Response Format
All responses are JSON with the following structure:
```json
{
  "status": "success|error",
  "data": {},
  "error": null
}
```

---

## Audio Endpoints

### Transcribe Audio
Converts audio file to text using OpenAI Whisper.

**Endpoint:** `POST /audio/transcribe`

**Parameters:**
- `file` (file, required) - Audio file (MP3, WAV, M4A, OGG, FLAC)
- `language` (string, optional) - Language code: `hi`, `pa`, `en` (default: `hi`)
- `user_id` (string, optional) - User ID for tracking

**Example:**
```bash
curl -X POST http://localhost:8000/api/v1/audio/transcribe \
  -F "file=@audio.mp3" \
  -F "language=hi" \
  -F "user_id=user123"
```

**Response:**
```json
{
  "status": "success",
  "text": "मेरा मकान मालिक बिना नोटिस दिए मुझे घर से निकालना चाहता है",
  "language": "hi",
  "duration": 12.5,
  "confidence": 0.95,
  "user_id": "user123",
  "transcription_id": "abc123"
}
```

### Get Supported Languages
**Endpoint:** `GET /audio/supported-languages`

**Response:**
```json
{
  "supported_languages": [
    {"code": "hi", "name": "हिंदी"},
    {"code": "pa", "name": "ਪੰਜਾਬੀ"},
    {"code": "en", "name": "English"}
  ]
}
```

### Validate Audio
Validates audio file format and duration.

**Endpoint:** `POST /audio/validate-audio`

**Parameters:**
- `file` (file, required) - Audio file

**Response:**
```json
{
  "valid": true,
  "duration": 15.5,
  "format": "audio/mpeg"
}
```

---

## Analysis Endpoints

### Analyze Dispute
Analyzes a legal dispute and identifies applicable laws.

**Endpoint:** `POST /analysis/analyze`

**Request Body:**
```json
{
  "description": "मेरा मकान मालिक बिना नोटिस दिए मुझे घर से निकालना चाहता है",
  "language": "hi",
  "state": "Delhi",
  "district": "New Delhi",
  "category": "eviction"
}
```

**Response:**
```json
{
  "case_id": "case_12345",
  "case_type": "eviction",
  "jurisdiction": {
    "state": "Delhi",
    "district": "New Delhi",
    "court_type": "District Court"
  },
  "applicable_laws": [
    {
      "section": "Section 21",
      "act": "Rent Control Act",
      "description": "किरायेदार को 30 दिन का नोटिस अनिवार्य है",
      "relevance_score": 0.95
    }
  ],
  "rights_summary": "आपको कम से कम 30 दिन का नोटिस देना अनिवार्य है।",
  "next_steps": [
    "नोटिस की जाँच करें",
    "आपत्ति पत्र भेजें",
    "अदालत में केस करें"
  ],
  "severity": "high"
}
```

### Get Dispute Types
**Endpoint:** `GET /analysis/dispute-types`

**Response:**
```json
{
  "dispute_types": [
    {
      "code": "eviction",
      "name": "Tenant Eviction",
      "description": "Illegal eviction or rent disputes",
      "icon": "🏘️"
    },
    {
      "code": "salary",
      "name": "Unpaid Salary",
      "description": "Labor disputes and wage recovery",
      "icon": "💰"
    }
  ]
}
```

### Get Courts by State
**Endpoint:** `GET /analysis/courts/{state}`

**Example:**
```bash
curl http://localhost:8000/api/v1/analysis/courts/Delhi
```

**Response:**
```json
{
  "state": "Delhi",
  "courts": [
    {
      "type": "Gram Panchayat / Mukhiya",
      "jurisdiction": "First point of contact for disputes",
      "contact": "Local village office",
      "fee": 0,
      "time": "1-2 weeks"
    },
    {
      "type": "Lok Adalat",
      "jurisdiction": "Minor disputes up to ₹10 lakhs",
      "contact": "District Court",
      "fee": 0,
      "time": "1-3 months"
    }
  ]
}
```

### Get Applicable Laws
**Endpoint:** `GET /analysis/laws/{state}/{case_type}`

**Example:**
```bash
curl http://localhost:8000/api/v1/analysis/laws/Delhi/eviction
```

---

## Document Endpoints

### Generate Document
Generates legal documents (notice, complaint, etc.)

**Endpoint:** `POST /documents/generate`

**Request Body:**
```json
{
  "case_id": "case_12345",
  "document_type": "legal_notice",
  "language": "hi",
  "user_details": {
    "name": "राज कुमार",
    "address": "123 मेन स्ट्रीट, दिल्ली",
    "phone": "98765432100"
  },
  "case_details": {
    "recipient_name": "राज सिंह",
    "subject": "किराये से संबंधित नोटिस",
    "state": "Delhi",
    "description": "किरायेदार 3 महीने की किराई देने से इंकार करता है"
  }
}
```

**Response:**
```json
{
  "document_id": "doc_12345",
  "case_id": "case_12345",
  "document_type": "legal_notice",
  "status": "generated",
  "content_preview": "यह राज कुमार की ओर से औपचारिक नोटिस है...",
  "format": "pdf",
  "filing_instructions": "1. 2 प्रतियाँ तैयार करें\n2. रजिस्टर्ड डाक से भेजें..."
}
```

### Get Document Templates
**Endpoint:** `GET /documents/templates/{document_type}`

**Example:**
```bash
curl "http://localhost:8000/api/v1/documents/templates/legal_notice?language=hi"
```

### Export to PDF
**Endpoint:** `POST /documents/export-pdf`

**Request Body:**
```json
{
  "case_id": "case_12345",
  "content": "दस्तावेज़ की सामग्री...",
  "document_type": "notice"
}
```

### Get Supported Documents
**Endpoint:** `GET /documents/supported-documents`

**Response:**
```json
{
  "supported_documents": [
    {
      "code": "legal_notice",
      "name": "Legal Notice",
      "description": "Formal notice before court filing",
      "use_cases": ["Eviction", "Salary recovery", "Property disputes"]
    }
  ]
}
```

### Get Filing Instructions
**Endpoint:** `GET /documents/filing-instructions/{document_type}/{state}`

**Example:**
```bash
curl http://localhost:8000/api/v1/documents/filing-instructions/legal_notice/Delhi
```

---

## Error Responses

### 400 Bad Request
```json
{
  "detail": "Invalid input: description is required"
}
```

### 401 Unauthorized
```json
{
  "detail": "Not authenticated"
}
```

### 404 Not Found
```json
{
  "detail": "Resource not found"
}
```

### 500 Server Error
```json
{
  "detail": "Internal server error"
}
```

---

## Rate Limiting
- 100 requests per minute per user (if implemented)
- Contact support for higher limits

## Webhooks
Future implementation for real-time notifications about case updates.

## SDK/Client Libraries
- Python: `pip install nyaymitra-client`
- JavaScript: `npm install nyaymitra-client`
- Flutter: Already integrated in mobile app
