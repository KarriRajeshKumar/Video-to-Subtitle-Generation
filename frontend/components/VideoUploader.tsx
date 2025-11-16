'use client'

import { useState, useCallback } from 'react'
import { useDropzone } from 'react-dropzone'
import axios from 'axios'
import LanguageSelector from './LanguageSelector'
import ModelSelector from './ModelSelector'

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

interface VideoUploaderProps {
  onUploadComplete: (uploadId: string, videoUrl: string) => void
  onProcessingStart: () => void
  onTranscriptionComplete: (result: any) => void
  onProgressUpdate: (progress: number) => void
}

export default function VideoUploader({
  onUploadComplete,
  onProcessingStart,
  onTranscriptionComplete,
  onProgressUpdate,
}: VideoUploaderProps) {
  const [isUploading, setIsUploading] = useState(false)
  const [language, setLanguage] = useState('en')
  const [modelSize, setModelSize] = useState('base')

  const onDrop = useCallback(async (acceptedFiles: File[]) => {
    const file = acceptedFiles[0]
    if (!file) return

    setIsUploading(true)
    onProgressUpdate(10)

    try {
      // Step 1: Upload video
      const formData = new FormData()
      formData.append('file', file)
      formData.append('language', language)
      formData.append('model_size', modelSize)

      const uploadResponse = await axios.post(
        `${API_URL}/api/upload`,
        formData,
        {
          headers: {
            'Content-Type': 'multipart/form-data',
          },
        }
      )

      const { upload_id } = uploadResponse.data
      onProgressUpdate(30)

      // Step 2: Start transcription
      onProcessingStart()
      onProgressUpdate(40)

      const transcribeResponse = await axios.post(
        `${API_URL}/api/transcribe/${upload_id}`,
        {
          language,
          model_size: modelSize,
        }
      )

      onProgressUpdate(90)

      // Step 3: Get video URL
      const videoUrl = `${API_URL}/api/video/${upload_id}`

      // Step 4: Complete
      onUploadComplete(upload_id, videoUrl)
      onTranscriptionComplete(transcribeResponse.data)
      onProgressUpdate(100)

    } catch (error: any) {
      console.error('Upload/transcription error:', error)
      alert(
        error.response?.data?.detail || 
        'An error occurred during upload or transcription'
      )
    } finally {
      setIsUploading(false)
    }
  }, [language, modelSize, onUploadComplete, onProcessingStart, onTranscriptionComplete, onProgressUpdate])

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'video/*': ['.mp4', '.avi', '.mov', '.mkv', '.webm'],
    },
    maxFiles: 1,
    disabled: isUploading,
  })

  return (
    <div className="bg-white dark:bg-slate-800 rounded-lg shadow-lg p-6">
      <h2 className="text-2xl font-semibold mb-4 text-gray-900 dark:text-white">
        Upload Video
      </h2>

      {/* Language and Model Selectors */}
      <div className="grid grid-cols-2 gap-4 mb-4">
        <LanguageSelector
          value={language}
          onChange={setLanguage}
          disabled={isUploading}
        />
        <ModelSelector
          value={modelSize}
          onChange={setModelSize}
          disabled={isUploading}
        />
      </div>

      {/* Dropzone */}
      <div
        {...getRootProps()}
        className={`
          border-2 border-dashed rounded-lg p-8 text-center cursor-pointer
          transition-colors duration-200
          ${
            isDragActive
              ? 'border-primary-500 bg-primary-50 dark:bg-primary-900/20'
              : 'border-gray-300 dark:border-gray-600 hover:border-primary-400'
          }
          ${isUploading ? 'opacity-50 cursor-not-allowed' : ''}
        `}
      >
        <input {...getInputProps()} />
        <div className="space-y-4">
          <svg
            className="mx-auto h-12 w-12 text-gray-400"
            stroke="currentColor"
            fill="none"
            viewBox="0 0 48 48"
          >
            <path
              d="M28 8H12a4 4 0 00-4 4v20m32-12v8m0 0v8a4 4 0 01-4 4H12a4 4 0 01-4-4v-4m32-4l-3.172-3.172a4 4 0 00-5.656 0L28 28M8 32l9.172-9.172a4 4 0 015.656 0L28 28m0 0l4 4m4-24h8m-4-4v8m-12 4h.02"
              strokeWidth={2}
              strokeLinecap="round"
              strokeLinejoin="round"
            />
          </svg>
          {isUploading ? (
            <div>
              <p className="text-lg font-medium text-gray-700 dark:text-gray-300">
                Processing...
              </p>
              <p className="text-sm text-gray-500 dark:text-gray-400 mt-2">
                Please wait while we transcribe your video
              </p>
            </div>
          ) : isDragActive ? (
            <p className="text-lg font-medium text-primary-600 dark:text-primary-400">
              Drop the video here
            </p>
          ) : (
            <div>
              <p className="text-lg font-medium text-gray-700 dark:text-gray-300">
                Drag & drop a video file here
              </p>
              <p className="text-sm text-gray-500 dark:text-gray-400 mt-2">
                or click to select (MP4, AVI, MOV, MKV, WebM)
              </p>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}

