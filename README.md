# Cerevyn - Video-to-Subtitle Generation System

A production-ready full-stack web application for automatically generating subtitles from video files using OpenAI Whisper. Upload videos, extract audio, perform speech-to-text transcription, and download subtitles in SRT/VTT formats with live preview.

![Cerevyn Architecture](https://img.shields.io/badge/Status-Production%20Ready-success)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-009688)
![Next.js](https://img.shields.io/badge/Next.js-14.0.4-black)
![Whisper](https://img.shields.io/badge/Whisper-Large%20v3-00A67E)

## 🎯 Features

- ✅ **Video Upload** - Support for MP4, AVI, MOV, MKV, WebM formats
- ✅ **Audio Extraction** - FFmpeg-powered audio extraction with noise reduction
- ✅ **Speech-to-Text** - High-accuracy transcription using OpenAI Whisper
- ✅ **Multi-Language Support** - English, Hindi, Spanish, French, German, and more
- ✅ **Subtitle Generation** - Automatic SRT and VTT file generation
- ✅ **Live Preview** - Real-time subtitle overlay on video player
- ✅ **Noise Reduction** - Audio enhancement filters for better transcription
- ✅ **Model Selection** - Choose from Tiny to Large v3 Whisper models
- ✅ **Modern UI** - Clean, responsive design with dark mode support

## 🏗️ Architecture

```mermaid
graph TB
    A[User Browser] -->|Upload Video| B[Next.js Frontend]
    B -->|POST /api/upload| C[FastAPI Backend]
    C -->|Save File| D[File Storage]
    C -->|Extract Audio| E[FFmpeg]
    E -->|Process Audio| F[Noise Reduction]
    F -->|Transcribe| G[Whisper STT]
    G -->|Generate| H[SRT/VTT Files]
    H -->|Return| C
    C -->|Stream Video| B
    C -->|Serve Subtitles| B
    B -->|Display| I[Video Player with Subtitles]
    
    style A fill:#e1f5ff
    style B fill:#0070f3
    style C fill:#009688
    style G fill:#00A67E
    style I fill:#ff6b6b
```

## 📁 Project Structure

```
Cerevyn/
├── backend/
│   ├── main.py                 # FastAPI application
│   ├── requirements.txt        # Python dependencies
│   ├── utils/
│   │   ├── audio_processor.py  # FFmpeg audio extraction
│   │   └── subtitle_generator.py # SRT/VTT generation
│   └── static/
│       ├── uploads/            # Uploaded videos
│       └── subtitles/          # Generated subtitle files
├── frontend/
│   ├── app/                    # Next.js App Router
│   │   ├── page.tsx            # Main page
│   │   ├── layout.tsx          # Root layout
│   │   └── globals.css         # Global styles
│   ├── components/
│   │   ├── VideoUploader.tsx   # File upload component
│   │   ├── VideoPlayer.tsx     # Video player with subtitles
│   │   ├── SubtitlePreview.tsx # Subtitle preview panel
│   │   ├── ProgressIndicator.tsx # Processing progress
│   │   ├── LanguageSelector.tsx # Language selection
│   │   └── ModelSelector.tsx   # Whisper model selection
│   ├── types/
│   │   └── index.ts            # TypeScript types
│   ├── package.json            # Node dependencies
│   └── tailwind.config.js      # Tailwind CSS config
├── .env.example                # Environment variables template
└── README.md                   # This file
```

## 🚀 Quick Start

### Prerequisites

- **Python 3.11+** and **Node.js 18+**
- **FFmpeg** installed (required for audio extraction)

### Local Development

#### Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Install FFmpeg**
   - **macOS**: `brew install ffmpeg`
   - **Ubuntu/Debian**: `sudo apt-get install ffmpeg`
   - **Windows**: Download from [ffmpeg.org](https://ffmpeg.org/download.html)

5. **Run backend**
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

#### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Set environment variable**
   ```bash
   echo "NEXT_PUBLIC_API_URL=http://localhost:8000" > .env.local
   ```

4. **Run frontend**
   ```bash
   npm run dev
   ```

5. **Access the application**
   - Frontend: http://localhost:3000

## 📖 API Documentation

### Endpoints

#### `POST /api/upload`
Upload a video file.

**Request:**
- `file`: Video file (multipart/form-data)
- `language`: Language code (optional, default: "en")
- `model_size`: Whisper model size (optional, default: "base")

**Response:**
```json
{
  "upload_id": "uuid-string",
  "filename": "video.mp4",
  "status": "uploaded",
  "message": "Video uploaded successfully"
}
```

#### `POST /api/transcribe/{upload_id}`
Transcribe uploaded video and generate subtitles.

**Request Body:**
```json
{
  "language": "en",
  "model_size": "base"
}
```

**Response:**
```json
{
  "upload_id": "uuid-string",
  "status": "completed",
  "transcription": "Full transcription text...",
  "language": "en",
  "duration": 120.5,
  "subtitles": {
    "srt": "/api/subtitles/{upload_id}.srt",
    "vtt": "/api/subtitles/{upload_id}.vtt"
  },
  "segments": [
    {
      "id": 1,
      "start": 0.0,
      "end": 5.2,
      "text": "First subtitle segment"
    }
  ]
}
```

#### `GET /api/subtitles/{filename}`
Download subtitle file (SRT or VTT).

#### `GET /api/video/{upload_id}`
Stream uploaded video file.

#### `GET /health`
Health check endpoint.

## 🎨 Usage Guide

1. **Upload Video**
   - Drag and drop a video file or click to select
   - Supported formats: MP4, AVI, MOV, MKV, WebM

2. **Select Options**
   - Choose transcription language (English, Hindi, etc.)
   - Select Whisper model size (Base recommended for balance)

3. **Process**
   - Video uploads automatically
   - Audio extraction begins
   - Transcription runs with progress indicator
   - Subtitles are generated

4. **Preview & Download**
   - Watch video with live subtitle overlay
   - View full transcription and segments
   - Download SRT or VTT files

## 🔧 Configuration

### Whisper Models

| Model | Size | Speed | Accuracy | Use Case |
|-------|------|-------|----------|----------|
| tiny | ~39M | Fastest | Lower | Quick tests |
| base | ~74M | Fast | Good | **Recommended** |
| small | ~244M | Medium | Better | High quality |
| medium | ~769M | Slow | High | Professional |
| large-v3 | ~1550M | Slowest | Best | Maximum accuracy |

### Supported Languages

- English (en)
- Hindi (hi)
- Spanish (es)
- French (fr)
- German (de)
- Italian (it)
- Portuguese (pt)
- Russian (ru)
- Japanese (ja)
- Korean (ko)
- Chinese (zh)
- Auto-detect (auto)

## 🧪 Testing

### Test Backend API

```bash
# Health check
curl http://localhost:8000/health

# Upload video
curl -X POST http://localhost:8000/api/upload \
  -F "file=@test_video.mp4" \
  -F "language=en" \
  -F "model_size=base"
```

### Test Frontend

```bash
cd frontend
npm run build
npm start
```

## 📝 Environment Variables

### Backend (.env)

```env
PORT=8000
HOST=0.0.0.0
WHISPER_MODEL_SIZE=base
CORS_ORIGINS=http://localhost:3000
```

### Frontend (.env.local)

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## 🛠️ Troubleshooting

### FFmpeg Not Found
- Install FFmpeg using your system's package manager
- **macOS**: `brew install ffmpeg`
- **Ubuntu/Debian**: `sudo apt-get install ffmpeg`
- **Windows**: Download from [ffmpeg.org](https://ffmpeg.org/download.html)

### Whisper Model Download
- Models download automatically on first use
- Large models may take time to download
- Check internet connection

### CORS Errors
- Ensure backend CORS origins include frontend URL
- Check `CORS_ORIGINS` environment variable

### Port Conflicts
- Change ports in environment variables or command line arguments
- Backend default: 8000
- Frontend default: 3000

## 🚢 Deployment

### Production Considerations

1. **Environment Variables**
   - Set production API URLs
   - Configure CORS for production domain
   - Use environment-specific model sizes

2. **File Storage**
   - Use cloud storage (S3, GCS) for production
   - Implement file cleanup policies
   - Set upload size limits

3. **Performance**
   - Use larger Whisper models for accuracy
   - Implement caching for repeated videos
   - Consider background job processing

4. **Security**
   - Add authentication/authorization
   - Validate file types and sizes
   - Implement rate limiting
   - Use HTTPS

### Deploy to Cloud

#### AWS/GCP/Azure
- Use container services (ECS, Cloud Run, Container Instances)
- Configure load balancers
- Set up auto-scaling

#### VPS
- Run backend and frontend as systemd services
- Configure reverse proxy (Nginx)
- Set up SSL certificates

## 📄 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📧 Support

For issues and questions, please open an issue on GitHub.

---

**Built with ❤️ using FastAPI, Next.js, and OpenAI Whisper**

