"""Whisper Service for Audio Transcription"""

import logging
from typing import Optional
from app.config import settings

logger = logging.getLogger(__name__)


class WhisperService:
    """Service for handling audio transcription using Whisper"""
    
    def __init__(self):
        """Initialize Whisper service"""
        self.model_size = settings.WHISPER_MODEL_SIZE
        self.model = None
        self._load_model()
    
    def _load_model(self):
        """Load Whisper model"""
        try:
            # Lazy import to avoid dependency if not needed
            import whisper
            self.model = whisper.load_model(self.model_size)
            logger.info(f"Whisper model {self.model_size} loaded successfully")
        except ModuleNotFoundError:
            logger.warning("Whisper module not installed. Audio transcription will not be available. Install with: pip install openai-whisper")
            self.model = None
        except Exception as e:
            logger.error(f"Failed to load Whisper model: {e}")
            self.model = None
    
    async def transcribe(
        self,
        audio_path: str,
        language: str = "hi"
    ) -> dict:
        """
        Transcribe audio file to text
        
        Args:
            audio_path: Path to audio file
            language: Language code (hi, pa, en)
        
        Returns:
            Dictionary with transcribed text and metadata
        """
        try:
            if not self.model:
                return {
                    "text": "[WHISPER NOT AVAILABLE - Install openai-whisper to enable audio transcription]",
                    "language": language,
                    "duration": 0,
                    "confidence": 0.0,
                    "error": "Whisper module not installed"
                }
            
            # Transcribe using Whisper
            result = self.model.transcribe(
                audio_path,
                language=language,
                verbose=False
            )
            
            return {
                "text": result.get("text", ""),
                "language": language,
                "duration": result.get("duration", 0),
                "confidence": result.get("confidence", 0.5)
            }
        except Exception as e:
            logger.error(f"Transcription error: {e}")
            raise
