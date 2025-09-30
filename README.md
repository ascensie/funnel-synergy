# Zenyu - All-in-One Business Management Platform

Zenyu is a comprehensive business management platform specifically designed for Dutch SMBs and ZZP'ers (freelancers). It provides an integrated workflow from lead capture to payment collection, addressing the unique needs of the Dutch market.

## 🚀 Features

- **Lead Pipeline Management**: Visual pipeline with drag-and-drop functionality
- **Dutch Quote System**: Professional templates with proper Dutch formatting (€1.234,56)
- **Payment Integration**: iDEAL and Bancontact support for seamless payments
- **Automation**: Email sequences, quote follow-ups, and payment reminders
- **Multi-tenant**: Secure data isolation for multiple organizations
- **Localization**: Full Dutch and English language support

## 🏗️ Tech Stack

- **Frontend**: Next.js 14, React 18, TypeScript, Tailwind CSS
- **Backend**: Supabase (PostgreSQL, Auth, Realtime, Storage)
- **UI Components**: Radix UI with shadcn/ui patterns
- **State Management**: Zustand
- **Email**: React Email with Resend
- **Payments**: Mollie/Stripe for iDEAL and Bancontact
- **Monorepo**: Turborepo with npm workspaces

## 📦 Project Structure

```
zenyu/
├── apps/
│   ├── web/          # Next.js frontend application
│   └── api/          # Backend API (if needed beyond Supabase)
├── packages/
│   ├── shared/       # Shared types and utilities
│   ├── ui/           # Shared UI components
│   └── email/        # React Email templates
├── docs/             # Documentation
└── supabase/         # Database migrations and functions
```

## 🛠️ Prerequisites

- Node.js 20.11.0 or higher
- npm 10.0.0 or higher
- Docker (for local Supabase)
- Supabase CLI
- Supabase account (for production)
- Mollie/Stripe account (for payments)

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/your-org/zenyu.git
cd zenyu
```

### 2. Install dependencies

```bash
npm install
```

### 3. Set up environment variables

Create `.env.local` file in `apps/web`:

```env
# Supabase
NEXT_PUBLIC_SUPABASE_URL=your_supabase_url
NEXT_PUBLIC_SUPABASE_ANON_KEY=your_supabase_anon_key
SUPABASE_SERVICE_ROLE_KEY=your_service_role_key

# App
NEXT_PUBLIC_APP_URL=http://localhost:3000

# Email (Resend)
RESEND_API_KEY=your_resend_api_key

# Payment (Mollie)
MOLLIE_API_KEY=your_mollie_api_key
```

### 4. Start Supabase locally

```bash
npm run db:start
```

This will start a local Supabase instance with:
- PostgreSQL database on port 54322
- Supabase Studio on http://localhost:54323
- API on http://localhost:54321

### 5. Start development server

```bash
npm run dev
```

The application will be available at:
- Web app: http://localhost:3000

## 📝 Development

### Available Scripts

- `npm run dev` - Start all apps in development mode
- `npm run build` - Build all apps and packages
- `npm run lint` - Run ESLint across the monorepo
- `npm run typecheck` - Run TypeScript type checking
- `npm run format` - Format code with Prettier
- `npm run test` - Run tests (when implemented)

### Database Scripts

- `npm run db:start` - Start local Supabase instance
- `npm run db:stop` - Stop local Supabase instance
- `npm run db:reset` - Reset database and run migrations
- `npm run db:types` - Generate TypeScript types from database
- `npm run db:migrate` - Create a new migration
- `npm run db:seed` - Seed database with test data

### Working with Packages

To add a dependency to a specific workspace:

```bash
# Add to web app
npm install package-name -w @zenyu/web

# Add to shared package
npm install package-name -w @zenyu/shared
```

### Code Style

- TypeScript strict mode is enabled
- ESLint and Prettier are configured
- Dutch comments are allowed and encouraged
- Use Dutch number formatting (€1.234,56)

## 🧪 Testing

Tests will be implemented following a test-after approach:
- Unit tests for business logic (80% coverage target)
- Integration tests for payment flows
- E2E tests for critical user journeys

## 🚢 Deployment

Zenyu is designed to be deployed on:
- **Frontend**: Vercel
- **Backend**: Supabase Cloud (EU region)
- **Monitoring**: Sentry

## 📚 Documentation

- [Product Requirements](./docs/prd/index.md)
- [Architecture Overview](./docs/architecture.md)
- [API Documentation](./docs/api.md)

## 🤝 Contributing

1. Create a feature branch from `main`
2. Make your changes following our coding standards
3. Ensure all tests pass and linting is clean
4. Submit a pull request with a clear description

## 📄 License

This project is proprietary software. All rights reserved.

## 🆘 Support

For support, email support@zenyu.nl or join our Slack channel.

---

Built with ❤️ for Dutch SMBs and ZZP'ers