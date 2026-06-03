# NyayMitra - Voice-First Legal Aid for India

**Fighting judicial backlog with AI that speaks your language.**

## The Problem
- India's judicial system has 50M+ pending cases (would take 300+ years to resolve)
- Existing legal AI tools are built for lawyers and judges
- 80% of India's population can't afford a ₹5,000 lawyer's first consultation
- No legal AI exists for farmers, workers, and tenants

## The Solution
NyayMitra is a voice-first AI system that:
1. Takes your problem in Hindi/Punjabi (spoken)
2. Identifies applicable laws automatically
3. Explains your rights in simple language
4. Drafts legal notices
5. Guides you to the right court
6. Generates ready-to-file complaints

**No legal literacy needed. No English needed.**

## What It Does

### User Journey
```
User speaks in Hindi/Punjabi
    ↓
Whisper transcribes audio
    ↓
LLM analyzes dispute type & jurisdiction
    ↓
System identifies applicable laws
    ↓
AI explains rights in simple language
    ↓
Auto-generates legal documents
    ↓
User submits complaint to court
```

## Tech Stack

### Backend
- **Framework**: FastAPI with Python 3.10+
- **Voice**: OpenAI Whisper (for Hindi/Punjabi transcription)
- **LLM**: Claude/GPT fine-tuned on Indian legal corpus
- **Document Generation**: LangChain
- **Database**: PostgreSQL
- **Deployment**: Docker + AWS/GCP

### Mobile
- **Framework**: Flutter 3.10+
- **State Management**: Provider/Riverpod
- **Voice Recording**: audio_recorder_plugin
- **API Integration**: Dio HTTP client

### Legal Corpus
- **Data Source**: Indian Kanoon (2 crore+ free judgments)
- **Coverage**: All major Indian acts and sections
- **Jurisdictions**: All Indian states supported
- **Document Types**: Notices, complaints, appeals

## Project Structure
```
NyayMitra/
│
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                 # FastAPI app
│   │   ├── config.py               # Configuration
│   │   ├── routes/
│   │   │   ├── __init__.py
│   │   │   ├── audio.py            # Voice processing
│   │   │   ├── analysis.py         # Legal analysis
│   │   │   └── documents.py        # Document generation
│   │   ├── services/
│   │   │   ├── whisper_service.py  # Speech-to-text
│   │   │   ├── llm_service.py      # LLM integration
│   │   │   ├── document_service.py # Document generation
│   │   │   └── jurisdiction_service.py
│   │   ├── models/
│   │   │   ├── case.py
│   │   │   ├── user.py
│   │   │   └── document.py
│   │   └── utils/
│   │       ├── validators.py
│   │       ├── formatters.py
│   │       └── logging_config.py
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env.example
│
├── mobile/
│   ├── lib/
│   │   ├── main.dart               # App entry point
│   │   ├── screens/
│   │   │   ├── home_screen.dart
│   │   │   ├── recording_screen.dart
│   │   │   ├── analysis_screen.dart
│   │   │   ├── document_screen.dart
│   │   │   └── results_screen.dart
│   │   ├── services/
│   │   │   ├── api_service.dart    # Backend API calls
│   │   │   ├── audio_service.dart  # Voice recording
│   │   │   └── document_service.dart
│   │   └── widgets/
│   │       ├── recording_button.dart
│   │       ├── document_viewer.dart
│   │       └── jurisdiction_selector.dart
│   ├── pubspec.yaml
│   ├── android/
│   └── ios/
│
├── legal_corpus/
│   ├── templates/
│   │   ├── notice_eviction.md      # Eviction notice template
│   │   ├── notice_salary.md        # Salary dispute notice
│   │   ├── notice_property.md      # Property dispute notice
│   │   └── complaint_template.md   # General complaint template
│   ├── jurisdiction/
│   │   ├── courts.json             # Court hierarchy data
│   │   ├── acts.json               # Indian acts mapping
│   │   └── sections.json           # IPC/CPC sections
│   └── README.md
│
├── docs/
│   ├── ARCHITECTURE.md             # System design
│   ├── API_DOCUMENTATION.md        # API endpoints
│   ├── SETUP_GUIDE.md              # Installation guide
│   ├── LEGAL_FRAMEWORK.md          # Legal concepts
│   └── DEPLOYMENT.md               # Production deployment
│
├── docker-compose.yml
├── .env.example
├── .gitignore
├── requirements.txt
├── package.json (if using Node scripts)
└── README.md
```

## Quick Start

### Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python -m app.main
```

### Mobile Setup
```bash
cd mobile
flutter pub get
flutter run
```

## API Endpoints

### Voice Analysis
```
POST /api/v1/analyze/voice
Content-Type: multipart/form-data

{
  "audio_file": <audio.wav>,
  "language": "hi" | "pa",
  "state": "Maharashtra",
  "district": "Pune"
}

Response:
{
  "case_id": "uuid",
  "case_type": "eviction",
  "jurisdiction": {...},
  "applicable_laws": [...],
  "severity": "high",
  "simple_explanation": "Your landlord must give 30 days notice..."
}
```

### Document Generation
```
POST /api/v1/documents/generate
{
  "case_id": "uuid",
  "document_type": "legal_notice",
  "user_details": {...},
  "case_details": {...}
}

Response:
{
  "document_id": "uuid",
  "document_url": "...",
  "document_format": "pdf",
  "filing_instructions": "..."
}
```

## Legal Coverage

### Dispute Types
- Tenant disputes (eviction, rent)
- Labor disputes (unpaid salary, contracts)
- Property disputes (land grabbing, boundary)
- Consumer disputes (defective goods)
- Family law (maintenance, succession)
- Criminal harassment

### Courts Supported
- District Courts
- High Courts (state-level)
- Supreme Court guidance
- Lok Adalats (community courts)

### Acts Covered
- Indian Penal Code (IPC)
- Code of Civil Procedure (CPC)
- Code of Criminal Procedure (CrPC)
- Rent Control Acts (state-wise)
- Labor Laws (Wage Act, ESI, etc.)
- Land Acquisition Act

## Development Roadmap

### Phase 1: MVP (Months 1-2)
- [x] Project scaffolding
- [ ] Backend voice pipeline
- [ ] LLM integration (3-5 dispute types)
- [ ] Flutter basic UI
- [ ] 50 legal document templates

### Phase 2: Expansion (Months 3-4)
- [ ] Support all major dispute types
- [ ] Multi-language support (Hindi, Punjabi, Tamil)
- [ ] Court filing integration
- [ ] Payment integration (free tier + premium)

### Phase 3: Scale (Months 5+)
- [ ] Government partnership
- [ ] IndiaAI Innovation Challenge submission
- [ ] State government integrations
- [ ] Legal AI API for other platforms

## Deployment

### Environment Variables
```
OPENAI_API_KEY=...
CLAUDE_API_KEY=...
DATABASE_URL=postgresql://...
WHISPER_MODEL_SIZE=base  # or small, medium, large
JWT_SECRET=...
FIREBASE_CONFIG=...
```

### Docker Deployment
```bash
docker-compose up -d
```

## Contributing
This project is early-stage. Guidelines coming soon.

## Legal Disclaimer
NyayMitra provides general legal information, not legal advice. Users should consult qualified lawyers for complex cases.

## License
MIT (open-sourced for social impact)

## Contact
- Email: contact@nyaymitra.in
- Twitter: @NyayMitra
- GitHub Issues: [Report bugs here]

---

**Built with ❤️ for India's 50 million pending cases.**

**Nominated for: IndiaAI Innovation Challenge 2026 (₹5.25 crore prize pool)**
