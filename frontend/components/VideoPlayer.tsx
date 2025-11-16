'use client'

import { useState, useRef, useEffect } from 'react'
import ReactPlayer from 'react-player'
import { SubtitleSegment } from '@/types'

interface VideoPlayerProps {
  videoUrl: string
  subtitles?: {
    srt: string
    vtt: string
  }
  segments: SubtitleSegment[]
}

export default function VideoPlayer({
  videoUrl,
  subtitles,
  segments,
}: VideoPlayerProps) {
  const [currentTime, setCurrentTime] = useState(0)
  const [currentSubtitle, setCurrentSubtitle] = useState<string>('')
  const playerRef = useRef<ReactPlayer>(null)

  useEffect(() => {
    // Find current subtitle based on playback time
    const activeSegment = segments.find(
      (seg) => currentTime >= seg.start && currentTime <= seg.end
    )
    setCurrentSubtitle(activeSegment?.text || '')
  }, [currentTime, segments])

  const handleProgress = (state: { playedSeconds: number }) => {
    setCurrentTime(state.playedSeconds)
  }

  return (
    <div className="bg-white dark:bg-slate-800 rounded-lg shadow-lg p-6">
      <h2 className="text-2xl font-semibold mb-4 text-gray-900 dark:text-white">
        Video Preview
      </h2>

      <div className="relative w-full aspect-video bg-black rounded-lg overflow-hidden mb-4">
        <ReactPlayer
          ref={playerRef}
          url={videoUrl}
          controls
          width="100%"
          height="100%"
          onProgress={handleProgress}
          config={{
            file: {
              attributes: {
                crossOrigin: 'anonymous',
              },
              tracks: subtitles?.vtt
                ? [
                    {
                      kind: 'subtitles',
                      src: subtitles.vtt.startsWith('http') ? subtitles.vtt : `${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}${subtitles.vtt}`,
                      srcLang: 'en',
                      default: true,
                    },
                  ]
                : [],
            },
          }}
        />

        {/* Custom Subtitle Overlay */}
        {currentSubtitle && (
          <div className="absolute bottom-16 left-0 right-0 px-4">
            <div className="bg-black/75 text-white text-center py-2 px-4 rounded-lg mx-auto max-w-4xl">
              <p className="text-lg font-medium">{currentSubtitle}</p>
            </div>
          </div>
        )}
      </div>

      {subtitles && (
        <div className="text-sm text-gray-600 dark:text-gray-400">
          Subtitles loaded and ready
        </div>
      )}
    </div>
  )
}

