# Quickstart Guide: Next.js Hydration Mismatch Fix

## Overview
This guide explains how to fix Next.js hydration mismatch errors with theme toggle components using the mounted state pattern.

## Problem
When using client-side theme management (e.g., next-themes) in Next.js, the server renders one theme icon while the client renders another, causing hydration errors.

## Solution
Use the mounted state guard pattern:

```jsx
'use client';

import { useState, useEffect } from 'react';
import { Sun, Moon } from 'lucide-react';
import { useTheme } from 'next-themes';

export function ThemeToggle() {
  const { theme, setTheme } = useTheme();
  const [mounted, setMounted] = useState(false);

  useEffect(() => {
    setMounted(true);
  }, []);

  return (
    <button
      onClick={() => setTheme(theme === 'dark' ? 'light' : 'dark')}
      aria-label={theme === 'dark' ? 'Switch to light mode' : 'Switch to dark mode'}
    >
      {mounted ? (
        theme === 'dark' ? <Sun size={24} /> : <Moon size={24} />
      ) : (
        <div style={{ width: '24px', height: '24px' }} aria-hidden="true" />
      )}
    </button>
  );
}
```

## Key Points
- Add mounted state using useState
- Set mounted to true in useEffect after component mounts
- Only render theme-dependent content after mounting
- Provide consistent fallback during server render
- Avoid typeof window !== 'undefined' checks