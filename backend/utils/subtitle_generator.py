# import logging
# from pathlib import Path
# from datetime import timedelta
# from typing import List, Dict

# logger = logging.getLogger(__name__)

# class SubtitleGenerator:
#     """
#     Generates SRT and VTT subtitle files from Whisper transcription segments
#     """
    
#     def format_timestamp(self, seconds: float) -> str:
#         """
#         Format seconds to SRT timestamp format (HH:MM:SS,mmm)
#         """
#         td = timedelta(seconds=seconds)
#         total_seconds = int(td.total_seconds())
#         hours, remainder = divmod(total_seconds, 3600)
#         minutes, seconds = divmod(remainder, 60)
#         milliseconds = int((td.total_seconds() - total_seconds) * 1000)
#         return f"{hours:02d}:{minutes:02d}:{seconds:02d},{milliseconds:03d}"
    
#     def format_timestamp_vtt(self, seconds: float) -> str:
#         """
#         Format seconds to VTT timestamp format (HH:MM:SS.mmm)
#         """
#         td = timedelta(seconds=seconds)
#         total_seconds = int(td.total_seconds())
#         hours, remainder = divmod(total_seconds, 3600)
#         minutes, seconds = divmod(remainder, 60)
#         milliseconds = int((td.total_seconds() - total_seconds) * 1000)
#         return f"{hours:02d}:{minutes:02d}:{seconds:02d}.{milliseconds:03d}"
    
#     def generate_srt(self, segments: List[Dict], output_path: Path):
#         """
#         Generate SRT subtitle file from segments
        
#         Args:
#             segments: List of transcription segments from Whisper
#             output_path: Path to output SRT file
#         """
#         try:
#             with open(output_path, "w", encoding="utf-8") as f:
#                 for i, segment in enumerate(segments, start=1):
#                     start_time = self.format_timestamp(segment.get("start", 0))
#                     end_time = self.format_timestamp(segment.get("end", 0))
#                     text = segment.get("text", "").strip()
                    
#                     if not text:
#                         continue
                    
#                     # Write SRT entry
#                     f.write(f"{i}\n")
#                     f.write(f"{start_time} --> {end_time}\n")
#                     f.write(f"{text}\n\n")
            
#             logger.info(f"SRT file generated: {output_path}")
        
#         except Exception as e:
#             logger.error(f"Error generating SRT: {str(e)}")
#             raise
    
#     def generate_vtt(self, segments: List[Dict], output_path: Path):
#         """
#         Generate VTT subtitle file from segments
        
#         Args:
#             segments: List of transcription segments from Whisper
#             output_path: Path to output VTT file
#         """
#         try:
#             with open(output_path, "w", encoding="utf-8") as f:
#                 # Write VTT header
#                 f.write("WEBVTT\n\n")
                
#                 for segment in segments:
#                     start_time = self.format_timestamp_vtt(segment.get("start", 0))
#                     end_time = self.format_timestamp_vtt(segment.get("end", 0))
#                     text = segment.get("text", "").strip()
                    
#                     if not text:
#                         continue
                    
#                     # Write VTT entry
#                     f.write(f"{start_time} --> {end_time}\n")
#                     f.write(f"{text}\n\n")
            
#             logger.info(f"VTT file generated: {output_path}")
        
#         except Exception as e:
#             logger.error(f"Error generating VTT: {str(e)}")
#             raise

import logging
from pathlib import Path
from datetime import timedelta
from typing import List, Dict
import re

logger = logging.getLogger(__name__)

class SubtitleGenerator:
    """
    Generates SRT and VTT subtitle files from Whisper transcription segments
    Enhanced support for Telugu, Hindi, and other Unicode languages
    """
    
    def format_timestamp(self, seconds: float) -> str:
        """
        Format seconds to SRT timestamp format (HH:MM:SS,mmm)
        """
        td = timedelta(seconds=seconds)
        total_seconds = int(td.total_seconds())
        hours, remainder = divmod(total_seconds, 3600)
        minutes, seconds = divmod(remainder, 60)
        milliseconds = int((td.total_seconds() - total_seconds) * 1000)
        return f"{hours:02d}:{minutes:02d}:{seconds:02d},{milliseconds:03d}"
    
    def format_timestamp_vtt(self, seconds: float) -> str:
        """
        Format seconds to VTT timestamp format (HH:MM:SS.mmm)
        """
        td = timedelta(seconds=seconds)
        total_seconds = int(td.total_seconds())
        hours, remainder = divmod(total_seconds, 3600)
        minutes, seconds = divmod(remainder, 60)
        milliseconds = int((td.total_seconds() - total_seconds) * 1000)
        return f"{hours:02d}:{minutes:02d}:{seconds:02d}.{milliseconds:03d}"
    
    def sanitize_text(self, text: str) -> str:
        """
        Sanitize subtitle text for proper encoding and display
        Handles Telugu, Hindi, and other Unicode scripts
        
        Args:
            text: Raw text from transcription
            
        Returns:
            Sanitized text
        """
        if not text:
            return ""
        
        # Strip whitespace
        text = text.strip()
        
        # Remove control characters except newlines and tabs
        text = re.sub(r'[\x00-\x08\x0B-\x0C\x0E-\x1F\x7F]', '', text)
        
        # Normalize multiple spaces to single space
        text = re.sub(r' +', ' ', text)
        
        # Ensure text is valid UTF-8
        try:
            text.encode('utf-8')
        except UnicodeEncodeError as e:
            logger.warning(f"Unicode encoding issue: {str(e)}, attempting to fix")
            # Try to fix by removing problematic characters
            text = text.encode('utf-8', errors='ignore').decode('utf-8')
        
        return text
    
    def generate_srt(self, segments: List[Dict], output_path: Path):
        """
        Generate SRT subtitle file from segments
        Enhanced with UTF-8 BOM for better compatibility with Telugu/Hindi scripts
        
        Args:
            segments: List of transcription segments from Whisper
            output_path: Path to output SRT file
        """
        try:
            # Use UTF-8 with BOM for better compatibility with some players
            with open(output_path, "w", encoding="utf-8-sig") as f:
                segment_count = 0
                for i, segment in enumerate(segments, start=1):
                    start_time = self.format_timestamp(segment.get("start", 0))
                    end_time = self.format_timestamp(segment.get("end", 0))
                    text = self.sanitize_text(segment.get("text", ""))
                    
                    if not text:
                        continue
                    
                    # Write SRT entry
                    f.write(f"{i}\n")
                    f.write(f"{start_time} --> {end_time}\n")
                    f.write(f"{text}\n\n")
                    segment_count += 1
            
            logger.info(f"SRT file generated: {output_path} ({segment_count} segments)")
        
        except UnicodeEncodeError as e:
            logger.error(f"Unicode encoding error generating SRT: {str(e)}")
            raise RuntimeError(f"Failed to encode subtitle text: {str(e)}")
        except Exception as e:
            logger.error(f"Error generating SRT: {str(e)}")
            raise
    
    def generate_vtt(self, segments: List[Dict], output_path: Path):
        """
        Generate VTT subtitle file from segments
        Enhanced with UTF-8 encoding for Telugu/Hindi scripts
        
        Args:
            segments: List of transcription segments from Whisper
            output_path: Path to output VTT file
        """
        try:
            # Use UTF-8 for VTT (VTT spec recommends UTF-8)
            with open(output_path, "w", encoding="utf-8") as f:
                # Write VTT header with language hint
                f.write("WEBVTT\n")
                f.write("Kind: captions\n")
                f.write("Language: auto\n\n")
                
                segment_count = 0
                for segment in segments:
                    start_time = self.format_timestamp_vtt(segment.get("start", 0))
                    end_time = self.format_timestamp_vtt(segment.get("end", 0))
                    text = self.sanitize_text(segment.get("text", ""))
                    
                    if not text:
                        continue
                    
                    # Write VTT entry
                    f.write(f"{start_time} --> {end_time}\n")
                    f.write(f"{text}\n\n")
                    segment_count += 1
            
            logger.info(f"VTT file generated: {output_path} ({segment_count} segments)")
        
        except UnicodeEncodeError as e:
            logger.error(f"Unicode encoding error generating VTT: {str(e)}")
            raise RuntimeError(f"Failed to encode subtitle text: {str(e)}")
        except Exception as e:
            logger.error(f"Error generating VTT: {str(e)}")
            raise