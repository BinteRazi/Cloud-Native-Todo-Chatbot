# Implementation Plan: Fix Next.js Hydration Mismatch with Theme Toggle

## Technical Context

**Project**: Next.js App Router application with client-side theme management
**Issue**: Hydration mismatch error when rendering theme-dependent UI components
**Root Cause**: Server renders one theme icon while client renders another based on client-side theme state
**Solution Approach**: Implement mounted state guard pattern using useEffect to defer rendering of theme-dependent UI until after component mounts on client

**Key Technologies**:
- Next.js App Router (v16.1.2)
- React Client Components
- next-themes (client-side theme management)
- Lucide React (Sun/Moon icons)

**Unknowns**:
- No remaining unknowns - all have been resolved through research

## Constitution Check

This implementation plan complies with the hackathon-todo constitution:

- ✅ Will use React Client Components appropriately with 'use client' directive
- ✅ Will follow proper component structure for Next.js App Router
- ✅ Will maintain code quality standards as outlined in the constitution
- ✅ Will not introduce forbidden technologies or patterns

## Gates

**Pre-Implementation Checks**:
- [x] Locate existing theme toggle component in codebase (found in frontend/components/layout/header.tsx)
- [x] Verify current implementation causing hydration mismatch (confirmed at lines 38-42)
- [x] Ensure solution follows React best practices for SSR/CSR

**Implementation Gates**:
- [x] Solution must eliminate hydration errors
- [x] Theme switching functionality must remain intact
- [x] No use of `typeof window !== 'undefined'` checks
- [x] Proper accessibility considerations maintained

## Phase 0: Research & Unknown Resolution

### Research Tasks
1. Locate the Header component containing the theme toggle
2. Understand current theme implementation using next-themes
3. Identify best practices for handling hydration mismatches in Next.js

### Expected Outcomes
- Clear understanding of current implementation
- Confirmed location of problematic code
- Best practices for mounted state pattern

## Phase 1: Design & Implementation

### Data Model
- **Theme State**: Managed by next-themes, contains current theme (light/dark/system)
- **Mounted State**: Boolean indicating if component has mounted on client

### API Contracts
Not applicable - this is a UI component fix

### Implementation Strategy
1. Add `useState` hook to track mounted state
2. Use `useEffect` to set mounted to true after component mounts
3. Conditionally render theme-dependent content only after mount
4. Provide fallback placeholder during server render/hydration

## Phase 2: Implementation Plan

### Step 1: Locate and Analyze Current Implementation
- Search for theme toggle component
- Identify exact pattern `{theme === 'dark' ? <Sun /> : <Moon />}`
- Document current behavior

### Step 2: Implement Mounted Guard Pattern
- Add `const [mounted, setMounted] = useState(false)` state
- Add `useEffect` to set mounted to true after mount
- Modify rendering logic to use mounted guard

### Step 3: Test and Validate
- Verify hydration errors are resolved
- Confirm theme switching still works
- Check for any visual regressions

## Success Criteria
- Hydration errors eliminated from browser console
- Theme toggle continues to function properly
- Smooth user experience without flickering
- Solution follows React/Next.js best practices