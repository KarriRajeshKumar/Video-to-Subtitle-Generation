'use client'

import { useState } from 'react'
import axios from 'axios'
import { TranscriptionResult } from '@/types'

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

interface SubtitlePreviewProps {
  transcription: TranscriptionResult
  uploadId: string
}

export default function SubtitlePreview({
  transcription,
  uploadId,
}: SubtitlePreviewProps) {
  const [isDownloading, setIsDownloading] = useState<string | null>(null)

  const downloadFile = async (format: 'srt' | 'vtt') => {
    setIsDownloading(format)
    try {
      const response = await axios.get(
        `${API_URL}/api/subtitles/${uploadId}.${format}`,
        {
          responseType: 'blob',
        }
      )

      const url = window.URL.createObjectURL(new Blob([response.data]))
      const link = document.createElement('a')
      link.href = url
      link.setAttribute('download', `${uploadId}.${format}`)
      document.body.appendChild(link)
      link.click()
      link.remove()
      window.URL.revokeObjectURL(url)
    } catch (error) {
      console.error('Download error:', error)
      alert('Failed to download subtitle file')
    } finally {
      setIsDownloading(null)
    }
  }

  const formatTime = (seconds: number) => {
    const hours = Math.floor(seconds / 3600)
    const minutes = Math.floor((seconds % 3600) / 60)
    const secs = Math.floor(seconds % 60)
    return `${hours.toString().padStart(2, '0')}:${minutes.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`
  }

  return (
    <div className="bg-white dark:bg-slate-800 rounded-lg shadow-lg p-6">
      <div className="flex justify-between items-center mb-4">
        <h2 className="text-2xl font-semibold text-gray-900 dark:text-white">
          Subtitles
        </h2>
        <div className="flex gap-2">
          <button
            onClick={() => downloadFile('srt')}
            disabled={isDownloading !== null}
            className="px-4 py-2 bg-primary-600 text-white rounded-lg hover:bg-primary-700 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
          >
            {isDownloading === 'srt' ? 'Downloading...' : 'Download SRT'}
          </button>
          <button
            onClick={() => downloadFile('vtt')}
            disabled={isDownloading !== null}
            className="px-4 py-2 bg-primary-600 text-white rounded-lg hover:bg-primary-700 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
          >
            {isDownloading === 'vtt' ? 'Downloading...' : 'Download VTT'}
          </button>
        </div>
      </div>

      {/* Transcription Info */}
      <div className="mb-4 p-4 bg-gray-50 dark:bg-slate-700 rounded-lg">
        <div className="grid grid-cols-2 gap-4 text-sm">
          <div>
            <span className="text-gray-600 dark:text-gray-400">Language:</span>
            <span className="ml-2 font-medium text-gray-900 dark:text-white">
              {transcription.language?.toUpperCase() || 'Auto'}
            </span>
          </div>
          <div>
            <span className="text-gray-600 dark:text-gray-400">Duration:</span>
            <span className="ml-2 font-medium text-gray-900 dark:text-white">
              {formatTime(transcription.duration || 0)}
            </span>
          </div>
        </div>
      </div>

      {/* Full Transcription Text */}
      <div className="mb-4">
        <h3 className="text-lg font-semibold mb-2 text-gray-900 dark:text-white">
          Full Transcription
        </h3>
        <div className="p-4 bg-gray-50 dark:bg-slate-700 rounded-lg max-h-48 overflow-y-auto">
          <p className="text-gray-800 dark:text-gray-200 whitespace-pre-wrap">
            {transcription.transcription}
          </p>
        </div>
      </div>

      {/* Subtitle Segments */}
      <div>
        <h3 className="text-lg font-semibold mb-2 text-gray-900 dark:text-white">
          Subtitle Segments
        </h3>
        <div className="space-y-2 max-h-96 overflow-y-auto">
          {transcription.segments?.map((segment, index) => (
            <div
              key={index}
              className="p-3 bg-gray-50 dark:bg-slate-700 rounded-lg border-l-4 border-primary-500"
            >
              <div className="flex justify-between items-start mb-1">
                <span className="text-xs text-gray-500 dark:text-gray-400">
                  {formatTime(segment.start)} → {formatTime(segment.end)}
                </span>
                <span className="text-xs text-gray-500 dark:text-gray-400">
                  #{segment.id || index + 1}
                </span>
              </div>
              <p className="text-gray-900 dark:text-white">{segment.text}</p>
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}

