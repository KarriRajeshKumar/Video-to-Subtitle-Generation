'use client'

interface ProgressIndicatorProps {
  progress: number
}

export default function ProgressIndicator({ progress }: ProgressIndicatorProps) {
  const getProgressStage = () => {
    if (progress < 30) return 'Uploading video...'
    if (progress < 50) return 'Extracting audio...'
    if (progress < 80) return 'Transcribing speech...'
    if (progress < 95) return 'Generating subtitles...'
    return 'Finalizing...'
  }

  return (
    <div className="bg-white dark:bg-slate-800 rounded-lg shadow-lg p-6">
      <h3 className="text-lg font-semibold mb-4 text-gray-900 dark:text-white">
        Processing
      </h3>
      
      <div className="space-y-2">
        <div className="flex justify-between text-sm text-gray-600 dark:text-gray-400 mb-2">
          <span>{getProgressStage()}</span>
          <span>{Math.round(progress)}%</span>
        </div>
        
        <div className="w-full bg-gray-200 dark:bg-gray-700 rounded-full h-3 overflow-hidden">
          <div
            className="bg-primary-600 h-full rounded-full transition-all duration-300 ease-out"
            style={{ width: `${progress}%` }}
          />
        </div>
      </div>
    </div>
  )
}

