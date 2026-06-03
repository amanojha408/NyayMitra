"""Audio Processing Routes"""

from fastapi import APIRouter, UploadFile, File, Form, HTTPException, status
from typing import Optional
import logging
import uuid
import tempfile
import os
from app.services.whisper_service import WhisperService

router = APIRouter(prefix="/audio")
logger = logging.getLogger(__name__)

# Initialize Whisper service
whisper_service = WhisperService()


@router.post("/transcribe")
async def transcribe_audio(
    file: UploadFile = File(...),
    language: str = Form("hi"),
    user_id: Optional[str] = Form(None)
):
    """
    Transcribe audio file to text using Whisper
    
    Args:
        file: Audio file (MP3, WAV, M4A)
        language: Language code (hi, pa, en)
        user_id: Optional user ID for tracking
    
    Returns:
        Transcribed text and metadata
    """
    try:
        if not file.filename:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="File required"
            )
        
        # Validate audio file
        allowed_formats = ['audio/mpeg', 'audio/wav', 'audio/mp4', 'audio/ogg', 'audio/flac']
        if file.content_type not in allowed_formats:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Unsupported audio format. Allowed: {', '.join(allowed_formats)}"
            )
        
        # Save uploaded file temporarily
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as temp_file:
            content = await file.read()
            temp_file.write(content)
            temp_file_path = temp_file.name
        
        try:
            # Transcribe audio using Whisper
            result = await whisper_service.transcribe(temp_file_path, language)
            
            return {
                "status": "success",
                "text": result["text"],
                "language": result["language"],
                "duration": result["duration"],
                "confidence": result["confidence"],
                "user_id": user_id,
                "transcription_id": str(uuid.uuid4())
            }
        finally:
            # Clean up temp file
            if os.path.exists(temp_file_path):
                os.remove(temp_file_path)
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Audio transcription error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Audio transcription failed"
        )


@router.get("/supported-languages")
async def get_supported_languages():
    """Get list of supported languages"""
    return {
        "supported_languages": [
            {"code": "hi", "name": "Hindi"},
            {"code": "pa", "name": "Punjabi"},
            {"code": "en", "name": "English"}
        ]
    }


@router.post("/validate-audio")
async def validate_audio(file: UploadFile = File(...)):
    """Validate audio file format and duration"""
    try:
        import librosa
        
        with tempfile.NamedTemporaryFile(delete=False) as temp_file:
            content = await file.read()
            temp_file.write(content)
            temp_file_path = temp_file.name
        
        try:
            # Load audio and check duration
            y, sr = librosa.load(temp_file_path)
            duration = librosa.get_duration(y=y, sr=sr)
            
            # Minimum 5 seconds, maximum 30 minutes
            if duration < 5:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Audio too short (minimum 5 seconds)"
                )
            if duration > 1800:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Audio too long (maximum 30 minutes)"
                )
            
            return {
                "valid": True,
                "duration": duration,
                "format": file.content_type
            }
        finally:
            if os.path.exists(temp_file_path):
                os.remove(temp_file_path)
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Audio validation error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Audio validation failed"
        )


@router.get("/supported-languages")
async def get_supported_languages():
    """Get list of supported languages"""
    return {
        "languages": [
            {"code": "hi", "name": "Hindi", "native": "हिंदी"},
            {"code": "pa", "name": "Punjabi", "native": "ਪੰਜਾਬੀ"},
            {"code": "en", "name": "English", "native": "English"}
        ]
    }
