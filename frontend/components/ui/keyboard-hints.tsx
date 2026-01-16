import React from 'react';

interface KeyboardHintsProps {
  hints: { key: string; description: string }[];
  className?: string;
}

export function KeyboardHints({ hints, className = '' }: KeyboardHintsProps) {
  return (
    <div className={`text-xs text-neutral-500 dark:text-neutral-400 ${className}`}>
      <div className="flex flex-wrap gap-4">
        {hints.map((hint, index) => (
          <div key={index} className="flex items-center gap-1">
            <kbd className="px-2 py-1 text-xs rounded border bg-muted dark:bg-neutral-800 border-border">
              {hint.key}
            </kbd>
            <span>{hint.description}</span>
          </div>
        ))}
      </div>
    </div>
  );
}