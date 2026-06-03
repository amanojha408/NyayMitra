#!/bin/bash

# NyayMitra Quick Start Script
# This script helps you set up NyayMitra for development or production

set -e

echo "╔════════════════════════════════════════════════════════════╗"
echo "║     NyayMitra - Voice-First Legal Aid for India            ║"
echo "║                  Quick Start Setup                         ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

echo "✅ Docker found"

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

echo "✅ Docker Compose found"

# Create .env file if it doesn't exist
if [ ! -f backend/.env ]; then
    echo ""
    echo "📝 Creating .env file from template..."
    cp backend/.env.example backend/.env
    echo "✅ .env file created"
    echo ""
    echo "⚠️  Please update backend/.env with your API keys:"
    echo "   - OPENAI_API_KEY"
    echo "   - CLAUDE_API_KEY"
else
    echo "✅ .env file exists"
fi

echo ""
echo "🚀 Starting NyayMitra services..."
echo ""

# Start Docker services
docker-compose up -d

# Wait for services to be ready
echo ""
echo "⏳ Waiting for services to start..."
sleep 10

echo ""
echo "╔════════════════════════════════════════════════════════════╗"
echo "║                    🎉 All Set!                             ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""
echo "📍 Service URLs:"
echo "   • Backend API:    http://localhost:8000"
echo "   • API Docs:       http://localhost:8000/api/docs"
echo "   • Database:       postgresql://localhost:5432/nyaymitra"
echo "   • Redis:          redis://localhost:6379"
echo ""
echo "🛠️  Next Steps:"
echo "   1. Update backend/.env with your API keys"
echo "   2. Run migrations: docker-compose exec backend alembic upgrade head"
echo "   3. Start mobile: cd mobile && flutter run"
echo ""
echo "📚 Documentation:"
echo "   • Setup Guide:      docs/SETUP.md"
echo "   • API Docs:         docs/API.md"
echo "   • Architecture:     docs/ARCHITECTURE.md"
echo "   • Contributing:     CONTRIBUTING.md"
echo ""
echo "💡 Common Commands:"
echo "   • View logs:        docker-compose logs -f backend"
echo "   • Stop services:    docker-compose down"
echo "   • Reset database:   docker-compose exec backend alembic downgrade base && alembic upgrade head"
echo ""
echo "🆘 Need Help?"
echo "   • GitHub Issues:    https://github.com/yourusername/NyayMitra/issues"
echo "   • Email:            support@nyaymitra.com"
echo ""
