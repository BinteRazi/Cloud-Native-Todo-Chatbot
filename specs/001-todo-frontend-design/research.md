# Research: Todo Frontend Design

## Key Decisions and Findings

### 1. Next.js App Router Implementation
**Decision**: Use Next.js 16+ App Router with server components as default
**Rationale**: Aligns with modern Next.js patterns and the constitution's requirement to use server components by default. Provides better performance and server-side rendering capabilities.

**Alternatives considered**:
- Pages Router: Legacy approach, less performant
- Client-side only: Would violate constitution's server component preference

### 2. UI Component Strategy
**Decision**: Use shadcn/ui components as base with heavy customization
**Rationale**: Follows the constitution's requirement to use shadcn/ui components while allowing for the premium design aesthetic through customization.

**Alternatives considered**:
- Raw Tailwind: More work, less consistency
- Material UI: Doesn't align with constitution's shadcn/ui requirement
- Headless UI: Would require more custom styling

### 3. Styling Approach
**Decision**: Tailwind CSS only with custom configuration
**Rationale**: Directly follows the constitution's mandate to use Tailwind CSS only, avoiding CSS modules or styled-components.

**Alternatives considered**:
- CSS Modules: Forbidden by constitution
- Styled-components: Forbidden by constitution

### 4. Icon System
**Decision**: lucide-react icons only
**Rationale**: Constitution specifically mandates using lucide-react with specific sizing (16–20–24) and stroke width (1.8–2.2).

**Alternatives considered**:
- react-icons: Doesn't meet constitution's lucide-react requirement
- Custom SVGs: Would be more work than necessary

### 5. Animation Implementation
**Decision**: framer-motion for subtle animations
**Rationale**: Constitution specifically mentions framer-motion for fade-in and slide-up animations for new tasks.

**Alternatives considered**:
- CSS animations: Less flexible for complex interactions
- Framer Motion: Already specified in constitution

### 6. Theme Management
**Decision**: Custom theme provider with Tailwind dark mode
**Rationale**: Follows the constitution's requirements for perfect dark mode support without looking washed out.

**Alternatives considered**:
- Third-party theme libraries: Might not align with specific color requirements
- Manual CSS variables: More complex implementation

### 7. API Integration Strategy
**Decision**: Centralized API client in lib/api.ts with JWT auto-attach
**Rationale**: Directly follows the constitution's mandate for centralized API calls with JWT token handling.

**Alternatives considered**:
- Multiple API clients: Would violate centralization requirement
- Direct fetch calls: Would not handle JWT automatically

### 8. Responsive Design Approach
**Decision**: Mobile-first design with Tailwind responsive utilities
**Rationale**: Constitution emphasizes mobile-first approach with everything stacking cleanly on small screens.

**Alternatives considered**:
- Desktop-first: Contradicts constitution's mobile-first requirement

## Technical Unknowns Resolved

### API Endpoint Details
- Base URL pattern: `/api/{user_id}/`
- Task endpoints confirmed:
  - GET `/api/{user_id}/tasks` - List tasks with status query parameter
  - POST `/api/{user_id}/tasks` - Create task
  - GET `/api/{user_id}/tasks/{id}` - Get task detail
  - PUT `/api/{user_id}/tasks/{id}` - Update task
  - DELETE `/api/{user_id}/tasks/{id}` - Delete task
  - PATCH `/api/{user_id}/tasks/{id}/complete` - Toggle completion

### Authentication Flow
- JWT tokens will be attached automatically to API calls
- Token extraction from 'sub' claim for user_id comparison
- Bearer token format required for all authenticated requests

## Design System Decisions

### Color Palette
- Primary background: bg-white (light) / bg-neutral-950 (dark)
- Surface: bg-neutral-50/70 (light) / bg-neutral-900/50 (dark)
- Text primary: text-neutral-900 (light) / text-neutral-100 (dark)
- Text secondary: text-neutral-600 (light) / text-neutral-400 (dark)
- Accent: bg-indigo-600 hover:bg-indigo-700 text-white
- Danger: text-red-600 hover:text-red-700
- Success: text-emerald-600

### Typography
- Font: Inter (or default system sans-serif)
- Sizes: 14–16–20–24–32 scale
- Weights: 400/500/600

### Spacing
- Scale: 4–8–12–16 for padding/margin
- Emphasis on generous whitespace for minimal, calm design