# NyayMitra - Copilot Instructions

## Project Overview
NyayMitra is a voice-first AI legal aid system for non-lawyers in India. It uses Whisper for voice input, fine-tuned LLMs for legal analysis, and LangChain for document generation.

## Key Features
- Voice input in Hindi and Punjabi
- Automatic law identification
- Rights explanation in simple language
- Legal notice drafting
- Court filing recommendations
- Complaint document generation

## Project Structure
```
NyayMitra/
├── backend/          # Flask API with legal pipeline
├── mobile/           # Flutter mobile app
├── legal_corpus/     # Indian legal templates and jurisdiction data
├── docs/             # Documentation
└── .github/          # GitHub workflows and instructions
```

## Development Setup
1. Backend: Python 3.10+ with FastAPI/Flask
2. Mobile: Flutter 3.10+
3. LLM: Claude/GPT with legal fine-tuning
4. Speech: OpenAI Whisper

## Completion Checklist
- [x] Project structure created
- [ ] Backend API implemented
- [ ] Mobile app created
- [ ] Legal corpus populated
- [ ] Docker setup configured
- [ ] Deployment ready
- [ ] Documentation complete
- [ ] Testing implemented
