'use client'

import { useState } from 'react'
import VideoUploader from '@/components/VideoUploader'
import VideoPlayer from '@/components/VideoPlayer'
import SubtitlePreview from '@/components/SubtitlePreview'
import ProgressIndicator from '@/components/ProgressIndicator'
import { TranscriptionResult } from '@/types'

export default function Home() {
  const [uploadId, setUploadId] = useState<string | null>(null)
  const [videoUrl, setVideoUrl] = useState<string | null>(null)
  const [transcriptionResult, setTranscriptionResult] = useState<TranscriptionResult | null>(null)
  const [isProcessing, setIsProcessing] = useState(false)
  const [progress, setProgress] = useState(0)

  const handleUploadComplete = (id: string, url: string) => {
    setUploadId(id)
    setVideoUrl(url)
    setTranscriptionResult(null)
  }

  const handleTranscriptionComplete = (result: TranscriptionResult) => {
    setTranscriptionResult(result)
    setIsProcessing(false)
    setProgress(100)
  }

  const handleProcessingStart = () => {
    setIsProcessing(true)
    setProgress(0)
  }

  const handleProgressUpdate = (value: number) => {
    setProgress(value)
  }

  return (
    <main className="min-h-screen bg-gradient-to-br from-slate-50 to-slate-100 dark:from-slate-900 dark:to-slate-800">
      <div className="container mx-auto px-4 py-8 max-w-7xl">
        {/* Header */}
        <header className="text-center mb-8">
          <h1 className="text-4xl font-bold text-gray-900 dark:text-white mb-2">
            Cerevyn
          </h1>
          <p className="text-lg text-gray-600 dark:text-gray-300">
            Video to Subtitle Generation System
          </p>
        </header>

        {/* Main Content Grid */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          {/* Left Column - Upload & Video */}
          <div className="space-y-6">
            <VideoUploader
              onUploadComplete={handleUploadComplete}
              onProcessingStart={handleProcessingStart}
              onTranscriptionComplete={handleTranscriptionComplete}
              onProgressUpdate={handleProgressUpdate}
            />

            {isProcessing && (
              <ProgressIndicator progress={progress} />
            )}

            {videoUrl && (
              <VideoPlayer
                videoUrl={videoUrl}
                subtitles={transcriptionResult?.subtitles}
                segments={transcriptionResult?.segments || []}
              />
            )}
          </div>

          {/* Right Column - Subtitles */}
          <div className="space-y-6">
            {transcriptionResult && (
              <SubtitlePreview
                transcription={transcriptionResult}
                uploadId={uploadId || ''}
              />
            )}
          </div>
        </div>
      </div>
    </main>
  )
}

