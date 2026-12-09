# Abhivyakti 2026 — Quantum University Cultural Fest

![Users](https://img.shields.io/badge/Users-10%2C000%2B-ff6b35?style=for-the-badge)
![React](https://img.shields.io/badge/React-19-61DAFB?style=for-the-badge&logo=react&logoColor=black)
![Vite](https://img.shields.io/badge/Vite-8-646CFF?style=for-the-badge&logo=vite&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-v4-06B6D4?style=for-the-badge&logo=tailwindcss&logoColor=white)
![Deployed on Vercel](https://img.shields.io/badge/Vercel-Deployed-000000?style=for-the-badge&logo=vercel&logoColor=white)

Official web platform for **Abhivyakti 2026**, the flagship annual cultural fest of **Quantum University**, open to universities and schools across India.

---

## Traffic & Impact

| Metric | Details |
| :--- | :--- |
| **Total Reach** | **10,000+ active users** (students, participants, and visitors) |
| **Audience** | Inter-university & inter-school participants across India |
| **Core Purpose** | Central hub for event discovery, rulebooks, fest timeline, and registrations |
| **Hosting** | Edge-served SPA via Vercel (`vercel.json` rewrites) for fast load times under peak fest traffic |

---

## Platform Workflow

### 1. User Journey & Registration Flow

```mermaid
flowchart TD
    A["Visitor Lands on App (/)"] --> B["Animated Preloader & Security Guard"]
    B --> C["Home Page: Hero, Mega Events & Cultural Categories"]
    C --> D{"Choose Destination"}
    D -->|Explore Categories| E["Dance, Music, Fashion, Theatre, Fine Arts, Cuisine"]
    D -->|School Events| F["Inter-School Portal (/inter-school)"]
    D -->|Fest Highlights| G["Abhivyakti Journey (/journey)"]
    E --> H["View Event Details & Guidelines"]
    F --> I["Select Competition (Declamation, Fine Arts, Story Telling, Skit)"]
    I --> J["Open Interactive Rulebook Modal"]
    H --> K["Proceed to Official Registration Form"]
    J --> K
```

### 2. Development & Deployment Workflow

```mermaid
flowchart LR
    A["Local Development (Vite HMR)"] --> B["Lint Check (Oxlint)"]
    B --> C["Production Bundle (vite build)"]
    C --> D["GitHub Push (main)"]
    D --> E["Vercel Auto-Deploy (SPA Rewrites)"]
    E --> F["10,000+ Live Users"]
```

---

## Key Features

- **Interactive Cultural Experience**: Custom preloader, cursor spotlight, ember & cultural dust particles, floral mandala parallax, and polaroid photo marquee.
- **Event & Mega Event Showcases**: Dedicated sections for Dance, Music, Fashion, Theatre, Fine Arts, and Cuisine.
- **Inter-School Portal (`/inter-school`)**: Tailored competition cards with modal rulebooks and registration links.
- **Fest Journey (`/journey`)**: Visual showcase of Abhivyakti '26 milestones and highlights.
- **Mobile-First Performance**: Responsive layouts and asset optimization built to handle high concurrent fest traffic.

---

## Tech Stack

- **Frontend**: React 19, Vite 8, React Router v7
- **Styling**: Tailwind CSS v4, Google Fonts (`Outfit`, `Playfair Display`, `Poppins`, `Rozha One`, `Yatra One`)
- **Animations & 3D**: Framer Motion, Three.js (`@react-three/fiber`, `@react-three/drei`)
- **Icons & Utilities**: Lucide React, `qrcode`, `clsx`, `tailwind-merge`
- **Tooling & Hosting**: Oxlint, Vercel

---

## Project Structure

```text
├── public/          # Static assets (event posters, crew portraits, photo gallery)
├── src/
│   ├── assets/      # Bundled images and SVGs
│   ├── components/  # Shared & UI components (particles, cards, marquee, preloader)
│   ├── lib/         # Utility helpers
│   ├── pages/       # Route views (Home, InterSchool, Journey)
│   ├── App.jsx      # Router & global layout
│   └── main.jsx     # App entry point
├── scripts/         # Utility & asset-processing scripts
├── archive/         # Reference & legacy scratch files
├── old_site/        # Previous site snapshot
├── index.html       # HTML entry & fonts
├── package.json     # Dependencies & scripts
├── vite.config.js   # Vite + Tailwind config
└── vercel.json      # Vercel SPA routing config
```

---

## Local Setup

```bash
# Clone the repository
git clone https://github.com/indramohankumar/Abhivyakti.git
cd Abhivyakti

# Install dependencies
npm install

# Run development server
npm run dev

# Build for production
npm run build

# Run linter
npm run lint
```
