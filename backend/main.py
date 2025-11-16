# from fastapi import FastAPI, File, UploadFile, HTTPException, Body
# from fastapi.middleware.cors import CORSMiddleware
# from fastapi.responses import FileResponse, JSONResponse
# from fastapi.staticfiles import StaticFiles
# from pydantic import BaseModel
# import os
# import uuid
# import subprocess
# import json
# from pathlib import Path
# from typing import Optional
# import whisper
# import logging
# from datetime import timedelta

# from utils.subtitle_generator import SubtitleGenerator
# from utils.audio_processor import AudioProcessor

# # Configure logging
# logging.basicConfig(level=logging.INFO)
# logger = logging.getLogger(__name__)

# app = FastAPI(title="Cerevyn Video-to-Subtitle API", version="1.0.0")

# # Pydantic models
# class TranscribeRequest(BaseModel):
#     language: str = "en"
#     model_size: str = "base"

# # CORS middleware
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# # Create necessary directories
# UPLOAD_DIR = Path("static/uploads")
# SUBTITLE_DIR = Path("static/subtitles")
# UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
# SUBTITLE_DIR.mkdir(parents=True, exist_ok=True)

# # Mount static files
# app.mount("/static", StaticFiles(directory="static"), name="static")

# # Initialize Whisper model (lazy loading)
# whisper_model = None
# audio_processor = AudioProcessor()
# subtitle_generator = SubtitleGenerator()

# def get_whisper_model(model_size: str = "base"):
#     """Lazy load Whisper model"""
#     global whisper_model
#     if whisper_model is None:
#         logger.info(f"Loading Whisper model: {model_size}")
#         whisper_model = whisper.load_model(model_size)
#     return whisper_model

# @app.get("/")
# async def root():
#     return {"message": "Cerevyn Video-to-Subtitle API", "status": "running"}

# @app.get("/health")
# async def health():
#     return {"status": "healthy"}

# @app.post("/api/upload")
# async def upload_video(
#     file: UploadFile = File(...),
#     language: str = "en",
#     model_size: str = "base"
# ):
#     """
#     Upload video file and start transcription process
#     """
#     try:
#         # Validate file type
#         allowed_extensions = {".mp4", ".avi", ".mov", ".mkv", ".webm"}
#         file_ext = Path(file.filename).suffix.lower()
#         if file_ext not in allowed_extensions:
#             raise HTTPException(
#                 status_code=400,
#                 detail=f"Unsupported file type. Allowed: {', '.join(allowed_extensions)}"
#             )

#         # Generate unique ID for this upload
#         upload_id = str(uuid.uuid4())
#         video_path = UPLOAD_DIR / f"{upload_id}{file_ext}"
        
#         # Save uploaded file
#         logger.info(f"Saving video: {video_path}")
#         with open(video_path, "wb") as f:
#             content = await file.read()
#             f.write(content)
        
#         return JSONResponse({
#             "upload_id": upload_id,
#             "filename": file.filename,
#             "status": "uploaded",
#             "message": "Video uploaded successfully"
#         })
    
#     except Exception as e:
#         logger.error(f"Upload error: {str(e)}")
#         raise HTTPException(status_code=500, detail=str(e))

# @app.post("/api/transcribe/{upload_id}")
# async def transcribe_video(
#     upload_id: str,
#     request: TranscribeRequest = Body(...)
# ):
#     """
#     Extract audio, transcribe, and generate subtitles
#     """
#     language = request.language
#     model_size = request.model_size
#     try:
#         # Find video file
#         video_files = list(UPLOAD_DIR.glob(f"{upload_id}.*"))
#         if not video_files:
#             raise HTTPException(status_code=404, detail="Video file not found")
        
#         video_path = video_files[0]
#         audio_path = UPLOAD_DIR / f"{upload_id}_audio.wav"
        
#         # Step 1: Extract audio with noise reduction
#         logger.info(f"Extracting audio from {video_path}")
#         audio_path = audio_processor.extract_audio(video_path, audio_path)
        
#         # Step 2: Load Whisper model and transcribe
#         logger.info(f"Transcribing audio (language: {language}, model: {model_size})")
#         model = get_whisper_model(model_size)
        
#         # Transcribe with word-level timestamps
#         result = model.transcribe(
#             str(audio_path),
#             language=language if language != "auto" else None,
#             word_timestamps=True,
#             task="transcribe"
#         )
        
#         # Step 3: Generate subtitle files
#         logger.info("Generating subtitle files")
#         srt_path = SUBTITLE_DIR / f"{upload_id}.srt"
#         vtt_path = SUBTITLE_DIR / f"{upload_id}.vtt"
        
#         subtitle_generator.generate_srt(result["segments"], srt_path)
#         subtitle_generator.generate_vtt(result["segments"], vtt_path)
        
#         # Prepare response
#         response_data = {
#             "upload_id": upload_id,
#             "status": "completed",
#             "transcription": result["text"],
#             "language": result["language"],
#             "duration": result.get("duration", 0),
#             "subtitles": {
#                 "srt": f"/api/subtitles/{upload_id}.srt",
#                 "vtt": f"/api/subtitles/{upload_id}.vtt"
#             },
#             "segments": [
#                 {
#                     "id": i + 1,
#                     "start": seg.get("start", 0),
#                     "end": seg.get("end", 0),
#                     "text": seg.get("text", "")
#                 }
#                 for i, seg in enumerate(result["segments"])
#             ]
#         }
        
#         return JSONResponse(response_data)
    
#     except Exception as e:
#         logger.error(f"Transcription error: {str(e)}")
#         raise HTTPException(status_code=500, detail=str(e))

# @app.get("/api/subtitles/{filename}")
# async def get_subtitle_file(filename: str):
#     """
#     Download subtitle file (SRT or VTT)
#     """
#     subtitle_path = SUBTITLE_DIR / filename
#     if not subtitle_path.exists():
#         raise HTTPException(status_code=404, detail="Subtitle file not found")
    
#     media_type = "text/vtt" if filename.endswith(".vtt") else "text/srt"
#     return FileResponse(
#         subtitle_path,
#         media_type=media_type,
#         filename=filename,
#         headers={"Content-Disposition": f'attachment; filename="{filename}"'}
#     )

# @app.get("/api/video/{upload_id}")
# async def get_video(upload_id: str):
#     """
#     Stream video file
#     """
#     video_files = list(UPLOAD_DIR.glob(f"{upload_id}.*"))
#     if not video_files:
#         raise HTTPException(status_code=404, detail="Video file not found")
    
#     video_path = video_files[0]
#     return FileResponse(video_path, media_type="video/mp4")

# @app.delete("/api/cleanup/{upload_id}")
# async def cleanup(upload_id: str):
#     """
#     Clean up uploaded files and subtitles
#     """
#     try:
#         # Delete video and audio files
#         for file_path in UPLOAD_DIR.glob(f"{upload_id}*"):
#             file_path.unlink()
        
#         # Delete subtitle files
#         for file_path in SUBTITLE_DIR.glob(f"{upload_id}*"):
#             file_path.unlink()
        
#         return {"status": "cleaned", "upload_id": upload_id}
#     except Exception as e:
#         logger.error(f"Cleanup error: {str(e)}")
#         raise HTTPException(status_code=500, detail=str(e))

# if __name__ == "__main__":
#     import uvicorn
#     uvicorn.run(app, host="0.0.0.0", port=8000)

from fastapi import FastAPI, File, UploadFile, HTTPException, Body
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import os
import uuid
import subprocess
import json
from pathlib import Path
from typing import Optional
import whisper
import logging
from datetime import timedelta

from utils.subtitle_generator import SubtitleGenerator
from utils.audio_processor import AudioProcessor

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Cerevyn Video-to-Subtitle API", version="1.0.0")

# Pydantic models
class TranscribeRequest(BaseModel):
    language: str = "auto"
    model_size: str = "base"

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create necessary directories
UPLOAD_DIR = Path("static/uploads")
SUBTITLE_DIR = Path("static/subtitles")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
SUBTITLE_DIR.mkdir(parents=True, exist_ok=True)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Initialize Whisper model (lazy loading with model size support)
whisper_models = {}  # Cache models by size
audio_processor = AudioProcessor()
subtitle_generator = SubtitleGenerator()

# Language code mapping for normalization
LANGUAGE_CODE_MAP = {
    "telugu": "te",
    "hindi": "hi",
    "english": "en",
    "spanish": "es",
    "french": "fr",
    "german": "de",
    "italian": "it",
    "portuguese": "pt",
    "russian": "ru",
    "japanese": "ja",
    "korean": "ko",
    "chinese": "zh",
}

# Supported Whisper language codes
SUPPORTED_LANGUAGES = {
    "auto", "en", "hi", "te", "es", "fr", "de", "it", "pt", "ru", 
    "ja", "ko", "zh", "ar", "nl", "pl", "tr", "vi", "th", "id"
}

def normalize_language_code(language: str) -> str:
    """
    Normalize language code to Whisper format
    
    Args:
        language: Language code or name
        
    Returns:
        Normalized language code
    """
    if not language:
        return "auto"
    
    language = language.lower().strip()
    
    # Check if it's already a valid code
    if language in SUPPORTED_LANGUAGES:
        return language
    
    # Try mapping from name to code
    if language in LANGUAGE_CODE_MAP:
        return LANGUAGE_CODE_MAP[language]
    
    # Default to auto-detect if unknown
    logger.warning(f"Unknown language code '{language}', using auto-detect")
    return "auto"

def get_whisper_model(model_size: str = "base"):
    """
    Lazy load Whisper model with caching by model size
    
    Args:
        model_size: Whisper model size (tiny, base, small, medium, large)
        
    Returns:
        Loaded Whisper model
    """
    global whisper_models
    
    # Validate model size
    valid_sizes = ["tiny", "base", "small", "medium", "large"]
    if model_size not in valid_sizes:
        logger.warning(f"Invalid model size '{model_size}', using 'base'")
        model_size = "base"
    
    # Load model if not cached
    if model_size not in whisper_models:
        logger.info(f"Loading Whisper model: {model_size}")
        try:
            whisper_models[model_size] = whisper.load_model(model_size)
            logger.info(f"Successfully loaded Whisper model: {model_size}")
        except Exception as e:
            logger.error(f"Failed to load Whisper model {model_size}: {str(e)}")
            raise RuntimeError(f"Failed to load Whisper model: {str(e)}")
    
    return whisper_models[model_size]

@app.get("/")
async def root():
    return {"message": "Cerevyn Video-to-Subtitle API", "status": "running"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.post("/api/upload")
async def upload_video(
    file: UploadFile = File(...),
    language: str = "en",
    model_size: str = "base"
):
    """
    Upload video file and start transcription process
    """
    try:
        # Validate file type
        allowed_extensions = {".mp4", ".avi", ".mov", ".mkv", ".webm"}
        file_ext = Path(file.filename).suffix.lower()
        if file_ext not in allowed_extensions:
            raise HTTPException(
                status_code=400,
                detail=f"Unsupported file type. Allowed: {', '.join(allowed_extensions)}"
            )

        # Generate unique ID for this upload
        upload_id = str(uuid.uuid4())
        video_path = UPLOAD_DIR / f"{upload_id}{file_ext}"
        
        # Save uploaded file
        logger.info(f"Saving video: {video_path}")
        with open(video_path, "wb") as f:
            content = await file.read()
            f.write(content)
        
        return JSONResponse({
            "upload_id": upload_id,
            "filename": file.filename,
            "status": "uploaded",
            "message": "Video uploaded successfully"
        })
    
    except Exception as e:
        logger.error(f"Upload error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/transcribe/{upload_id}")
async def transcribe_video(
    upload_id: str,
    request: TranscribeRequest = Body(...)
):
    """
    Extract audio, transcribe, and generate subtitles
    Enhanced support for Telugu, Hindi, and other languages
    """
    try:
        # Normalize and validate language code
        language = normalize_language_code(request.language)
        model_size = request.model_size
        
        # Recommend larger models for Indian languages (Telugu, Hindi)
        if language in ["te", "hi"] and model_size in ["tiny", "base"]:
            logger.info(f"Recommendation: For better accuracy with {language}, consider using 'small' or 'medium' model size")
        
        # Find video file
        video_files = list(UPLOAD_DIR.glob(f"{upload_id}.*"))
        if not video_files:
            raise HTTPException(status_code=404, detail="Video file not found")
        
        video_path = video_files[0]
        audio_path = UPLOAD_DIR / f"{upload_id}_audio.wav"
        
        # Step 1: Extract audio with noise reduction
        logger.info(f"Extracting audio from {video_path} (language: {language})")
        try:
            audio_path = audio_processor.extract_audio(video_path, audio_path)
            logger.info(f"Audio extraction completed: {audio_path}")
        except Exception as e:
            logger.error(f"Audio extraction failed: {str(e)}")
            raise HTTPException(
                status_code=500,
                detail=f"Audio extraction failed: {str(e)}"
            )
        
        # Step 2: Load Whisper model and transcribe
        logger.info(f"Transcribing audio (language: {language}, model: {model_size})")
        try:
            model = get_whisper_model(model_size)
        except Exception as e:
            logger.error(f"Model loading failed: {str(e)}")
            raise HTTPException(
                status_code=500,
                detail=f"Failed to load Whisper model: {str(e)}"
            )
        
        # Prepare transcription parameters
        transcribe_kwargs = {
            "word_timestamps": True,
            "task": "transcribe",
            "fp16": False,  # Use FP32 for better compatibility
        }
        
        # Set language if not auto-detect
        if language != "auto":
            transcribe_kwargs["language"] = language
            logger.info(f"Using specified language: {language}")
        else:
            logger.info("Using auto language detection")
        
        # Transcribe with word-level timestamps
        try:
            logger.info("Starting transcription...")
            result = model.transcribe(str(audio_path), **transcribe_kwargs)
            
            # Log detected language if auto-detect was used
            detected_lang = result.get("language", "unknown")
            if language == "auto":
                logger.info(f"Auto-detected language: {detected_lang}")
            else:
                logger.info(f"Transcription completed for language: {detected_lang}")
            
            # Validate transcription result
            if not result.get("text") or not result.get("text").strip():
                logger.warning("Transcription resulted in empty text")
                raise HTTPException(
                    status_code=500,
                    detail="Transcription resulted in empty text. Please check audio quality or try a different model size."
                )
            
            # Validate segments
            segments = result.get("segments", [])
            if not segments:
                logger.warning("Transcription resulted in no segments")
                raise HTTPException(
                    status_code=500,
                    detail="Transcription resulted in no segments. Please check audio quality or try a different model size."
                )
            
            logger.info(f"Transcription successful: {len(segments)} segments, {len(result['text'])} characters")
            
        except Exception as e:
            logger.error(f"Transcription failed: {str(e)}")
            error_msg = str(e)
            if "language" in error_msg.lower():
                raise HTTPException(
                    status_code=400,
                    detail=f"Language '{language}' may not be supported by the selected model. Try 'auto' for auto-detection or a larger model size."
                )
            raise HTTPException(
                status_code=500,
                detail=f"Transcription failed: {error_msg}"
            )
        
        # Step 3: Generate subtitle files
        logger.info("Generating subtitle files...")
        srt_path = SUBTITLE_DIR / f"{upload_id}.srt"
        vtt_path = SUBTITLE_DIR / f"{upload_id}.vtt"
        
        try:
            subtitle_generator.generate_srt(segments, srt_path)
            subtitle_generator.generate_vtt(segments, vtt_path)
            logger.info(f"Subtitle files generated successfully: {srt_path}, {vtt_path}")
        except Exception as e:
            logger.error(f"Subtitle generation failed: {str(e)}")
            raise HTTPException(
                status_code=500,
                detail=f"Failed to generate subtitle files: {str(e)}"
            )
        
        # Prepare response
        response_data = {
            "upload_id": upload_id,
            "status": "completed",
            "transcription": result["text"],
            "language": detected_lang,
            "duration": result.get("duration", 0),
            "subtitles": {
                "srt": f"/api/subtitles/{upload_id}.srt",
                "vtt": f"/api/subtitles/{upload_id}.vtt"
            },
            "segments": [
                {
                    "id": i + 1,
                    "start": seg.get("start", 0),
                    "end": seg.get("end", 0),
                    "text": seg.get("text", "").strip()
                }
                for i, seg in enumerate(segments)
                if seg.get("text", "").strip()  # Only include non-empty segments
            ]
        }
        
        logger.info(f"Transcription completed successfully for upload_id: {upload_id}")
        return JSONResponse(response_data)
    
    except HTTPException:
        # Re-raise HTTP exceptions as-is
        raise
    except Exception as e:
        logger.error(f"Transcription error: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Transcription error: {str(e)}"
        )

@app.get("/api/subtitles/{filename}")
async def get_subtitle_file(filename: str):
    """
    Download subtitle file (SRT or VTT)
    """
    subtitle_path = SUBTITLE_DIR / filename
    if not subtitle_path.exists():
        raise HTTPException(status_code=404, detail="Subtitle file not found")
    
    media_type = "text/vtt" if filename.endswith(".vtt") else "text/srt"
    return FileResponse(
        subtitle_path,
        media_type=media_type,
        filename=filename,
        headers={"Content-Disposition": f'attachment; filename="{filename}"'}
    )

@app.get("/api/video/{upload_id}")
async def get_video(upload_id: str):
    """
    Stream video file
    """
    video_files = list(UPLOAD_DIR.glob(f"{upload_id}.*"))
    if not video_files:
        raise HTTPException(status_code=404, detail="Video file not found")
    
    video_path = video_files[0]
    return FileResponse(video_path, media_type="video/mp4")

@app.delete("/api/cleanup/{upload_id}")
async def cleanup(upload_id: str):
    """
    Clean up uploaded files and subtitles
    """
    try:
        # Delete video and audio files
        for file_path in UPLOAD_DIR.glob(f"{upload_id}*"):
            file_path.unlink()
        
        # Delete subtitle files
        for file_path in SUBTITLE_DIR.glob(f"{upload_id}*"):
            file_path.unlink()
        
        return {"status": "cleaned", "upload_id": upload_id}
    except Exception as e:
        logger.error(f"Cleanup error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)