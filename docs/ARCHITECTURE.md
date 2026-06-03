# NyayMitra Architecture Guide

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        Flutter Mobile App                   │
│  (Hindi/Punjabi UI, Voice Input, Document Viewer)           │
└──────────────────────┬──────────────────────────────────────┘
                       │ HTTP/REST API
                       ▼
┌─────────────────────────────────────────────────────────────┐
│                    FastAPI Backend (8000)                   │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │   Audio      │  │  Analysis    │  │  Documents   │     │
│  │   Routes    │  │  Routes      │  │  Routes      │     │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘     │
│         │                 │                 │              │
│  ┌──────▼──────────────────▼─────────────────▼────────┐   │
│  │              Service Layer                        │    │
│  │  - WhisperService (Audio Transcription)          │    │
│  │  - LLMService (Claude/GPT Integration)           │    │
│  │  - DocumentService (Doc Generation)              │    │
│  │  - JurisdictionService (Court & Law Mapping)     │    │
│  └──────┬──────────────────────────────────────────┘    │
│         │                                                │
│  ┌──────▼──────────────────────────────────────────┐    │
│  │         External Services Layer                │     │
│  │  - OpenAI Whisper API (Speech-to-Text)        │     │
│  │  - Claude/GPT API (Legal Analysis)            │     │
│  │  - LangChain (Document Generation)            │     │
│  └──────┬──────────────────────────────────────────┘    │
│         │                                                │
└─────────┼────────────────────────────────────────────────┘
          │
┌─────────▼────────────────────────────────────────────────┐
│           Data Layer & Persistence                       │
├─────────────────────────────────────────────────────────┤
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐ │
│  │ PostgreSQL   │  │   Redis      │  │ Legal Corpus │ │
│  │ (Cases, Docs)│  │  (Cache)     │  │ (JSON Data)  │ │
│  └──────────────┘  └──────────────┘  └──────────────┘ │
└─────────────────────────────────────────────────────────┘
```

## Data Flow

### Voice Input to Legal Analysis
1. User records audio in mobile app
2. Audio sent to backend via `/audio/transcribe`
3. Whisper transcribes to text in Hindi/Punjabi
4. Text sent to LLM for analysis
5. LLM identifies case type, applicable laws, rights
6. JurisdictionService adds court information
7. Complete analysis returned to mobile app

### Document Generation
1. User selects document type and fills form
2. Form data validated
3. Jinja2 template selected based on document type
4. Template rendered with user data
5. ReportLab converts to PDF
6. PDF returned for download/filing

## Key Components

### WhisperService
- Transcribes audio in Hindi, Punjabi, English
- Uses OpenAI's Whisper model
- Confidence scoring for accuracy

### LLMService
- Integrates Claude or GPT-4
- Analyzes legal disputes
- Explains rights in simple language
- Provides next steps and recommendations

### DocumentService
- Generates legal notices, complaints, petitions
- Uses Jinja2 templates
- Exports to PDF via ReportLab

### JurisdictionService
- Maps disputes to applicable laws
- Provides court hierarchy information
- State-specific legal information

## Database Schema

### Users Table
- id, phone, language, state, created_at

### Cases Table
- id, user_id, case_type, description, state, analysis_result

### Documents Table
- id, case_id, document_type, content, language, created_at

## Security

- JWT authentication for APIs
- Rate limiting (100 req/min per user)
- HTTPS only in production
- Encrypted PII storage
- SQL injection prevention via ORM

## Scalability

- Horizontal scaling with load balancer
- Database replication for read scaling
- Redis caching for frequently accessed data
- Async task queues for heavy operations (Celery)

## Monitoring

- API response time tracking
- Error rate monitoring
- LLM API cost tracking
- Database query performance analysis
- Structured JSON logging
└────────────────┬────────────────────────────────────┘
                 │
         ┌───────▼────────┐
         │ FastAPI Backend│
         └───────┬────────┘
                 │
     ┌───────────┼───────────┐
     │           │           │
     ▼           ▼           ▼
  ┌────────┐  ┌──────────┐  ┌──────────┐
  │Whisper │  │   LLM    │  │LangChain │
  │(Voice) │  │(Analysis)│  │  (Docs)  │
  └────────┘  └──────────┘  └──────────┘
                 │
                 ▼
         ┌─────────────────┐
         │   PostgreSQL    │
         │   (Persistence) │
         └─────────────────┘
```

## Components

### 1. Voice Processing Pipeline
- **Whisper**: Converts Hindi/Punjabi audio → text
- **Transcription Service**: Handles audio files
- **Language Detection**: Automatic language identification

### 2. Legal Analysis Engine
- **LLM Integration**: Claude/GPT for legal analysis
- **Jurisdiction Service**: Maps case to courts/laws
- **Case Classification**: Dispute type detection

### 3. Document Generation
- **Template Engine**: Jinja2 templates for legal documents
- **LangChain Integration**: Context-aware document generation
- **PDF Export**: ReportLab for PDF creation

### 4. Database Layer
- **PostgreSQL**: Persistent case/user data
- **Schema**: Cases, Users, Documents, Analysis
- **Migrations**: Alembic for version control

### 5. API Layer
- **FastAPI**: REST API endpoints
- **Authentication**: JWT tokens
- **Rate Limiting**: Prevent abuse

## Data Flow

### Case Analysis Flow
```
User speaks (Hindi/Punjabi)
    ↓
Whisper transcription
    ↓
LLM analysis (Claude/GPT)
    ↓
Case classification
    ↓
Law identification
    ↓
Rights explanation
    ↓
API returns results
```

### Document Generation Flow
```
Case data from analysis
    ↓
Select template
    ↓
Fill context variables
    ↓
Render with LangChain
    ↓
Export to PDF
    ↓
Return to user
```

## API Endpoints

### Audio Processing
- `POST /api/v1/audio/transcribe` - Transcribe audio
- `GET /api/v1/audio/supported-languages` - Get languages

### Legal Analysis
- `POST /api/v1/analysis/analyze` - Analyze dispute
- `GET /api/v1/analysis/dispute-types` - Get categories
- `GET /api/v1/analysis/courts/{state}` - Get court info

### Document Generation
- `POST /api/v1/documents/generate` - Generate document
- `GET /api/v1/documents/templates` - Get templates
- `GET /api/v1/documents/{id}` - Get document
- `DELETE /api/v1/documents/{id}` - Delete document

## Security

### Authentication
- JWT tokens for API access
- Token refresh mechanism
- User session management

### Data Protection
- HTTPS only in production
- Sensitive data encryption
- User data anonymization option

### Rate Limiting
- 100 requests per minute per user
- Burst handling with queue
- IP-based rate limiting

## Scalability

### Horizontal Scaling
- Stateless backend (can run multiple instances)
- Redis for session management
- Load balancer for traffic distribution

### Caching
- Redis cache for frequently accessed laws
- Document template caching
- LLM response caching

### Database Optimization
- Indexed queries for fast retrieval
- Partitioned tables for large datasets
- Read replicas for scaling reads

## Deployment

### Docker
- Containerized FastAPI backend
- PostgreSQL in separate container
- Docker Compose for orchestration

### Cloud Platforms
- AWS: EC2 + RDS + S3
- GCP: Cloud Run + Cloud SQL
- Azure: App Service + SQL Database

## Monitoring

### Logging
- Structured logging with Structlog
- Log aggregation with ELK/CloudWatch
- Error tracking with Sentry

### Metrics
- API response times
- LLM API usage/cost
- Document generation success rate
- Audio transcription accuracy
