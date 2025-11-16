export interface SubtitleSegment {
  id?: number
  start: number
  end: number
  text: string
}

export interface TranscriptionResult {
  upload_id: string
  status: string
  transcription: string
  language?: string
  duration?: number
  subtitles: {
    srt: string
    vtt: string
  }
  segments: SubtitleSegment[]
}

