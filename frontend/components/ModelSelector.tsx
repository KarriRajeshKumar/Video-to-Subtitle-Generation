'use client'

interface ModelSelectorProps {
  value: string
  onChange: (value: string) => void
  disabled?: boolean
}

const MODELS = [
  { code: 'tiny', name: 'Tiny (Fastest, ~39M)', description: 'Fastest, lowest accuracy' },
  { code: 'base', name: 'Base (Balanced, ~74M)', description: 'Good balance' },
  { code: 'small', name: 'Small (Better, ~244M)', description: 'Better accuracy' },
  { code: 'medium', name: 'Medium (High, ~769M)', description: 'High accuracy' },
  { code: 'large-v3', name: 'Large v3 (Best, ~1550M)', description: 'Best accuracy, slowest' },
]

export default function ModelSelector({
  value,
  onChange,
  disabled,
}: ModelSelectorProps) {
  return (
    <div>
      <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
        Model Size
      </label>
      <select
        value={value}
        onChange={(e) => onChange(e.target.value)}
        disabled={disabled}
        className="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-lg bg-white dark:bg-slate-700 text-gray-900 dark:text-white focus:outline-none focus:ring-2 focus:ring-primary-500 disabled:opacity-50 disabled:cursor-not-allowed"
      >
        {MODELS.map((model) => (
          <option key={model.code} value={model.code}>
            {model.name}
          </option>
        ))}
      </select>
      <p className="mt-1 text-xs text-gray-500 dark:text-gray-400">
        {MODELS.find(m => m.code === value)?.description}
      </p>
    </div>
  )
}

