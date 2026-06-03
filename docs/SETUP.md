# NyayMitra - Setup & Development Guide

## Quick Start

### Prerequisites
- Python 3.10+
- Flutter 3.10+
- Docker & Docker Compose
- PostgreSQL 15
- Git

### Option 1: Docker Setup (Recommended)

```bash
# Clone the repository
git clone https://github.com/yourusername/NyayMitra.git
cd NyayMitra

# Create .env file
cat > backend/.env << EOF
DEBUG=True
DATABASE_URL=postgresql://nyaymitra:nyaymitra_dev@db:5432/nyaymitra
OPENAI_API_KEY=your_key_here
CLAUDE_API_KEY=your_key_here
JWT_SECRET=your-secret-key-change-in-production
EOF

# Start all services
docker-compose up -d

# Run database migrations
docker-compose exec backend python -m alembic upgrade head

# Access services
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/api/docs
# PostgreSQL: localhost:5432
# Redis: localhost:6379
```

### Option 2: Local Development Setup

#### Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env with your API keys

# Start PostgreSQL (if not using Docker)
# On macOS with Homebrew: brew services start postgresql
# On Linux: sudo service postgresql start

# Run migrations
alembic upgrade head

# Start development server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

#### Mobile Setup

```bash
# Navigate to mobile directory
cd mobile

# Get Flutter dependencies
flutter pub get

# Run on device/emulator
flutter run

# Build APK for Android
flutter build apk --release

# Build IPA for iOS
flutter build ios --release
```

## Architecture

### Backend API Structure

```
backend/
├── app/
│   ├── main.py              # FastAPI application entry
│   ├── config.py            # Configuration management
│   ├── models/              # Pydantic models
│   │   └── __init__.py      # Data models
│   ├── routes/              # API endpoints
│   │   ├── audio.py         # Voice input routes
│   │   ├── analysis.py      # Legal analysis routes
│   │   └── documents.py     # Document generation routes
│   ├── services/            # Business logic
│   │   ├── whisper_service.py       # Audio transcription
│   │   ├── llm_service.py           # LLM integration
│   │   ├── document_service.py      # Document generation
│   │   └── jurisdiction_service.py  # Jurisdiction data
│   └── utils/               # Utility functions
├── tests/                   # Test files
├── Dockerfile              # Docker configuration
└── requirements.txt        # Python dependencies
```

### API Endpoints

#### Audio Endpoints
- `POST /api/v1/audio/transcribe` - Transcribe audio to text
- `GET /api/v1/audio/supported-languages` - Get supported languages
- `POST /api/v1/audio/validate-audio` - Validate audio file

#### Analysis Endpoints
- `POST /api/v1/analysis/analyze` - Analyze a legal dispute
- `GET /api/v1/analysis/dispute-types` - Get dispute types
- `GET /api/v1/analysis/courts/{state}` - Get courts by state
- `POST /api/v1/analysis/transcript-analysis` - Analyze from transcript
- `GET /api/v1/analysis/laws/{state}/{case_type}` - Get applicable laws

#### Document Endpoints
- `POST /api/v1/documents/generate` - Generate legal documents
- `GET /api/v1/documents/templates/{document_type}` - Get document template
- `POST /api/v1/documents/export-pdf` - Export to PDF
- `GET /api/v1/documents/supported-documents` - Get supported document types

## Configuration

### Environment Variables

```env
# App Configuration
DEBUG=False
APP_NAME=NyayMitra
APP_VERSION=0.1.0

# Server
HOST=0.0.0.0
PORT=8000

# Database
DATABASE_URL=postgresql://user:password@localhost:5432/nyaymitra

# API Keys
OPENAI_API_KEY=your_openai_key
CLAUDE_API_KEY=your_claude_key

# Whisper Configuration
WHISPER_MODEL_SIZE=base  # tiny, base, small, medium, large
SUPPORTED_LANGUAGES=hi,pa,en

# LLM Configuration
LLM_PROVIDER=openai  # openai or claude
LLM_MODEL=gpt-4
LLM_TEMPERATURE=0.7
LLM_MAX_TOKENS=2000

# JWT
JWT_SECRET=your-secret-key-change-in-production
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

## Development Commands

### Backend

```bash
# Run tests
pytest backend/tests -v --cov=backend/app

# Code formatting
black backend/app

# Linting
pylint backend/app

# Type checking
mypy backend/app

# Run migrations
alembic upgrade head
alembic downgrade -1
alembic revision --autogenerate -m "Migration name"
```

### Mobile

```bash
# Format code
dart format lib/

# Analyze code
flutter analyze

# Run tests
flutter test

# Clean build
flutter clean

# Get dependencies
flutter pub get

# Update dependencies
flutter pub upgrade
```

## Deployment

### AWS Deployment

```bash
# Build Docker image
docker build -f backend/Dockerfile -t nyaymitra-backend:latest .

# Push to ECR
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin <account-id>.dkr.ecr.us-east-1.amazonaws.com
docker tag nyaymitra-backend:latest <account-id>.dkr.ecr.us-east-1.amazonaws.com/nyaymitra-backend:latest
docker push <account-id>.dkr.ecr.us-east-1.amazonaws.com/nyaymitra-backend:latest

# Deploy with ECS/Fargate
# Use CloudFormation or Terraform for infrastructure
```

### GCP Deployment

```bash
# Build and push to Container Registry
gcloud builds submit --tag gcr.io/<project-id>/nyaymitra-backend

# Deploy to Cloud Run
gcloud run deploy nyaymitra-backend \
  --image gcr.io/<project-id>/nyaymitra-backend \
  --platform managed \
  --region us-central1 \
  --set-env-vars DATABASE_URL=<connection_string>
```

## Troubleshooting

### Backend Issues

**Whisper model not loading**
```bash
# Download model manually
python -c "import whisper; whisper.load_model('base')"
```

**Database connection errors**
```bash
# Check PostgreSQL is running
psql -h localhost -U nyaymitra -d nyaymitra

# Reset database
alembic downgrade base
alembic upgrade head
```

### Mobile Issues

**Flutter dependencies not resolving**
```bash
flutter clean
rm -rf pubspec.lock
flutter pub get
```

**Build errors**
```bash
flutter clean
flutter pub get
flutter pub upgrade
```

## Contributing

1. Create feature branch: `git checkout -b feature/your-feature`
2. Commit changes: `git commit -am 'Add feature'`
3. Push to branch: `git push origin feature/your-feature`
4. Submit pull request

## License

GPL-3.0 License - See LICENSE file

## Support

For issues and support:
- GitHub Issues: https://github.com/yourusername/NyayMitra/issues
- Email: support@nyaymitra.com
- Discord: https://discord.gg/nyaymitra
