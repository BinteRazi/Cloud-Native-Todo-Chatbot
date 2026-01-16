# Data Model: Theme State Management

## Entities

### Theme State
- **Name**: Theme State
- **Fields**:
  - `theme`: string (possible values: 'light', 'dark', 'system')
  - `setTheme`: function to update theme
  - `resolvedTheme`: string (actual theme applied after system preference resolution)
  - `themes`: array of available themes
  - `themeSystem`: object containing theme management utilities

### Mounted State
- **Name**: Mounted State
- **Fields**:
  - `mounted`: boolean (indicates if component has mounted on client)

## Relationships
- Theme State is managed by next-themes context
- Mounted State is local component state that controls rendering of theme-dependent UI

## Validation Rules
- Theme value must be one of: 'light', 'dark', 'system'
- Mounted state must be boolean
- Theme-dependent UI only renders when mounted is true

## State Transitions
- Mounted state: false (initial) → true (after useEffect runs)
- Theme state: can transition between 'light', 'dark', 'system' based on user selection