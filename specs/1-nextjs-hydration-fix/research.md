# Research: Next.js Hydration Mismatch Fix

## Decision: Locate and Analyze Theme Toggle Component
**Rationale**: Found the problematic code in `frontend/components/layout/header.tsx` at lines 38-42 where `{theme === 'dark' ? <Sun className="h-5 w-5" /> : <Moon className="h-5 w-5" />}` causes hydration mismatch
**Alternatives considered**: None needed - issue clearly identified

## Decision: Theme Provider Implementation
**Rationale**: The theme context is properly implemented using `next-themes` in `frontend/providers/theme-provider.tsx` with standard setup
**Alternatives considered**: Different theme providers - decided to stick with `next-themes` as it's already established

## Decision: Solution Approach - Mounted State Guard
**Rationale**: Implement useState and useEffect to defer rendering of theme-dependent UI until after component mounts on client, ensuring server and client render identical initial content
**Alternatives considered**:
- Using `typeof window !== 'undefined'` checks (avoided as per requirements)
- Dynamic imports (overkill for this issue)
- CSS-based solutions (wouldn't address the core issue)

## Additional Findings
- The Header component is a client component (has 'use client' directive)
- Sun and Moon icons from lucide-react are properly imported
- useTheme hook from next-themes is correctly used
- The issue occurs because server renders with undefined theme state vs client rendering with actual theme state