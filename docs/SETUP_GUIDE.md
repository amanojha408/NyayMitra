# Setup Guide

## Prerequisites
- Python 3.10+
- Flutter 3.10+
- PostgreSQL 14+
- Docker & Docker Compose (optional)

## Backend Setup

### 1. Environment Setup
```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment
```bash
# Copy example env file
cp .env.example .env

# Edit .env with your API keys
OPENAI_API_KEY=your_key_here
CLAUDE_API_KEY=your_key_here
DATABASE_URL=postgresql://user:password@localhost:5432/nyaymitra
```

### 4. Database Setup
```bash
# Using Docker
docker run -d \
  -e POSTGRES_USER=nyaymitra \
  -e POSTGRES_PASSWORD=nyaymitra_dev \
  -e POSTGRES_DB=nyaymitra \
  -p 5432:5432 \
  postgres:15

# Or use your existing PostgreSQL
createdb nyaymitra
```

### 5. Run Backend
```bash
python -m app.main
# or
uvicorn app.main:app --reload
```

Backend will be available at `http://localhost:8000`

API docs: `http://localhost:8000/api/docs`

## Mobile Setup

### 1. Environment Setup
```bash
cd mobile
flutter pub get
```

### 2. Configure API
Edit `lib/services/api_service.dart`:
```dart
const String apiBaseUrl = 'http://localhost:8000/api/v1';
```

### 3. Run on Emulator
```bash
# Android
flutter emulators --launch Pixel_6_API_32
flutter run

# iOS (macOS only)
flutter run -d "iPhone 15"
```

### 4. Run on Physical Device
```bash
# Connect device via USB
flutter devices
flutter run -d <device_id>
```

## Docker Setup

### Quick Start
```bash
cd NyayMitra
docker-compose up -d
```

This will start:
- PostgreSQL on port 5432
- Backend API on port 8000
- Redis on port 6379

### Stop Services
```bash
docker-compose down
```

### View Logs
```bash
docker-compose logs -f backend
docker-compose logs -f db
```

## Development Workflow

### Backend Development
```bash
# Terminal 1: Run backend
cd backend
source venv/bin/activate
python -m app.main

# Terminal 2: Run tests
pytest

# Terminal 3: Code formatting
black . && isort .
```

### Mobile Development
```bash
# Terminal 1: Run app
cd mobile
flutter run

# Terminal 2: Build apk (Android)
flutter build apk

# Terminal 3: Build iOS
flutter build ios
```

## Troubleshooting

### Whisper Model Download
First run will download Whisper model (~100MB):
```bash
python -c "import whisper; whisper.load_model('base')"
```

### Database Connection Error
```bash
# Check if PostgreSQL is running
psql -U nyaymitra -d nyaymitra -c "SELECT 1"

# If using Docker
docker ps | grep postgres
docker-compose logs db
```

### API Connection Error
```bash
# Check if backend is running
curl http://localhost:8000/health

# Check logs
docker-compose logs backend
```

### Flutter Build Issues
```bash
# Clean build
flutter clean
flutter pub get
flutter run --verbose

# For specific platform
flutter pub cache repair
```

## Next Steps
1. Add API keys to `.env` file
2. Start services (Docker or manual)
3. Test backend: `http://localhost:8000/api/docs`
4. Run mobile app
5. Test voice recording and analysis
