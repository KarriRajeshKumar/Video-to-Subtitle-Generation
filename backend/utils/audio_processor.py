# import subprocess
# import logging
# from pathlib import Path
# import os

# logger = logging.getLogger(__name__)

# class AudioProcessor:
#     """
#     Handles audio extraction from video files using FFmpeg
#     Includes noise reduction and audio enhancement
#     """
    
#     def extract_audio(self, video_path: Path, output_path: Path) -> Path:
#         """
#         Extract audio from video with noise reduction
        
#         Args:
#             video_path: Path to input video file
#             output_path: Path to output audio file
            
#         Returns:
#             Path to extracted audio file
#         """
#         try:
#             # Check if FFmpeg is available
#             try:
#                 subprocess.run(
#                     ["ffmpeg", "-version"],
#                     capture_output=True,
#                     check=True
#                 )
#             except (subprocess.CalledProcessError, FileNotFoundError):
#                 raise RuntimeError(
#                     "FFmpeg not found. Please install FFmpeg: "
#                     "https://ffmpeg.org/download.html"
#                 )
            
#             logger.info(f"Extracting audio from {video_path} to {output_path}")
            
#             # FFmpeg command with noise reduction filter
#             # Using highpass and lowpass filters for basic noise reduction
#             # and normalization for better transcription quality
#             ffmpeg_cmd = [
#                 "ffmpeg",
#                 "-i", str(video_path),
#                 "-vn",  # No video
#                 "-acodec", "pcm_s16le",  # PCM 16-bit
#                 "-ar", "16000",  # Sample rate 16kHz (optimal for Whisper)
#                 "-ac", "1",  # Mono channel
# "-af", "pan=mono|c0=.9*c0+.1*c1, highpass=f=60, lowpass=f=10000, dynaudnorm=g=20, afftdn=nf=-25"
#   # Noise reduction and volume boost
#                 "-y",  # Overwrite output file
#                 str(output_path)
#             ]
            
#             result = subprocess.run(
#                 ffmpeg_cmd,
#                 capture_output=True,
#                 text=True,
#                 check=True
#             )
            
#             if not output_path.exists():
#                 raise RuntimeError("Audio extraction failed: output file not created")
            
#             logger.info(f"Audio extracted successfully: {output_path}")
#             return output_path
            
#         except subprocess.CalledProcessError as e:
#             logger.error(f"FFmpeg error: {e.stderr}")
#             raise RuntimeError(f"Audio extraction failed: {e.stderr}")
#         except Exception as e:
#             logger.error(f"Audio extraction error: {str(e)}")
#             raise
    
#     def get_audio_info(self, audio_path: Path) -> dict:
#         """
#         Get audio file information using FFprobe
#         """
#         try:
#             cmd = [
#                 "ffprobe",
#                 "-v", "quiet",
#                 "-print_format", "json",
#                 "-show_format",
#                 "-show_streams",
#                 str(audio_path)
#             ]
            
#             result = subprocess.run(
#                 cmd,
#                 capture_output=True,
#                 text=True,
#                 check=True
#             )
            
#             import json
#             return json.loads(result.stdout)
#         except Exception as e:
#             logger.error(f"Error getting audio info: {str(e)}")
#             return {}

import subprocess
import logging
from pathlib import Path
import os

logger = logging.getLogger(__name__)

class AudioProcessor:
    """
    Handles audio extraction from video files using FFmpeg
    Includes noise reduction and audio enhancement
    """
    
    def extract_audio(self, video_path: Path, output_path: Path) -> Path:
        """
        Extract audio from video with noise reduction
        
        Args:
            video_path: Path to input video file
            output_path: Path to output audio file
            
        Returns:
            Path to extracted audio file
        """
        try:
            # Check if FFmpeg is available
            try:
                subprocess.run(
                    ["ffmpeg", "-version"],
                    capture_output=True,
                    check=True
                )
            except (subprocess.CalledProcessError, FileNotFoundError):
                raise RuntimeError(
                    "FFmpeg not found. Please install FFmpeg: "
                    "https://ffmpeg.org/download.html"
                )
            
            logger.info(f"Extracting audio from {video_path} to {output_path}")
            
            # FFmpeg command with noise reduction filter
            # Optimized for speech recognition, especially for Indian languages
            # Using highpass and lowpass filters for basic noise reduction
            # and normalization for better transcription quality
            # Sample rate 16kHz is optimal for Whisper
            ffmpeg_cmd = [
                "ffmpeg",
                "-i", str(video_path),
                "-vn",  # No video
                "-acodec", "pcm_s16le",  # PCM 16-bit
                "-ar", "16000",  # Sample rate 16kHz (optimal for Whisper)
                "-ac", "1",  # Mono channel
                "-af", "pan=mono|c0=.9*c0+.1*c1, highpass=f=80, lowpass=f=8000, dynaudnorm=g=20, afftdn=nf=-25, volume=1.2",
                # Audio filters:
                # - pan: Convert to mono with balanced channel mixing
                # - highpass: Remove low-frequency noise (80Hz for better speech clarity)
                # - lowpass: Remove high-frequency noise (8kHz optimized for speech)
                # - dynaudnorm: Dynamic audio normalization
                # - afftdn: Advanced noise reduction
                # - volume: Slight volume boost for better transcription
                "-y",  # Overwrite output file
                str(output_path)
            ]
            
            result = subprocess.run(
                ffmpeg_cmd,
                capture_output=True,
                text=True,
                check=True
            )
            
            if not output_path.exists():
                raise RuntimeError("Audio extraction failed: output file not created")
            
            logger.info(f"Audio extracted successfully: {output_path}")
            return output_path
            
        except subprocess.CalledProcessError as e:
            logger.error(f"FFmpeg error: {e.stderr}")
            raise RuntimeError(f"Audio extraction failed: {e.stderr}")
        except Exception as e:
            logger.error(f"Audio extraction error: {str(e)}")
            raise
    
    def get_audio_info(self, audio_path: Path) -> dict:
        """
        Get audio file information using FFprobe
        """
        try:
            cmd = [
                "ffprobe",
                "-v", "quiet",
                "-print_format", "json",
                "-show_format",
                "-show_streams",
                str(audio_path)
            ]
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                check=True
            )
            
            import json
            return json.loads(result.stdout)
        except Exception as e:
            logger.error(f"Error getting audio info: {str(e)}")
            return {}