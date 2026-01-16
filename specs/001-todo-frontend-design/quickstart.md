# Quickstart Guide: Todo Frontend Design

## Prerequisites
- Node.js 18+ installed
- npm or yarn package manager
- Access to the backend API with valid endpoints

## Setup Instructions

### 1. Clone and Navigate
```bash
# Assuming monorepo structure with frontend/ directory
cd frontend
```

### 2. Install Dependencies
```bash
npm install
# or
yarn install
```

### 3. Environment Configuration
Create a `.env.local` file in the frontend directory:
```env
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:3000
```

### 4. Run Development Server
```bash
npm run dev
# or
yarn dev
```

The application will be available at `http://localhost:3000`

## Key Features Walkthrough

### Dashboard Navigation
1. Visit the dashboard at `/dashboard`
2. Use the collapsible sidebar to navigate between different views
3. Switch between "All", "Pending", and "Completed" task views

### Task Management
1. Click "Add Task" button to create a new task
2. Fill in the task details in the modal/form
3. Tasks will appear with smooth animations
4. Toggle completion status with the checkbox
5. Delete tasks using the trash icon

### Theme Switching
- Use the theme toggle in the header to switch between light and dark modes
- The interface will seamlessly transition without layout shifts

### Responsive Design
- On mobile devices, the sidebar collapses by default
- All elements stack cleanly for optimal mobile experience

## API Integration
The application automatically handles:
- JWT token attachment to all API requests
- Error handling for failed requests
- Loading states during data fetching
- User identification via the API's user_id parameter

## Component Structure
```
components/
├── ui/                 # Customized shadcn/ui components
├── task/
│   ├── task-card.tsx   # Individual task display component
│   ├── task-list.tsx   # List container for tasks
│   └── task-form.tsx   # Form for creating/editing tasks
├── layout/
│   ├── sidebar.tsx     # Collapsible navigation sidebar
│   └── header.tsx      # Application header with theme toggle
└── theme/
    └── theme-provider.tsx # Theme management provider
```

## Development Tips
- All interactive elements have hover, focus, and loading states
- Use Tailwind classes consistently for styling
- Place reusable utility functions in `lib/utils.ts`
- Store API-related functions in `lib/api.ts`
- Add new types to `types/index.ts`

## Testing
```bash
# Run unit tests
npm run test
# or
yarn test
```

## Building for Production
```bash
# Build the application
npm run build
# or
yarn build

# Start production server
npm start
# or
yarn start
```