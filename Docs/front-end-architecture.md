CRM Platform Frontend Architecture Document
Change Log
DateVersionDescriptionAuthor2024-01-201.0Initial frontend architectureSally (UX Expert)
Template and Framework Selection
Starter Template Decision
Selected: Vite + React

Using Vite 5.0.8 with React 18.2.0 template
TypeScript template for type safety
Fast HMR (Hot Module Replacement) for developer experience
Optimized production builds with code splitting

Project Initialization
bashnpm create vite@latest crm-frontend -- --template react-ts
cd crm-frontend
npm install
Frontend Tech Stack
Technology Stack Table
CategoryTechnologyVersionPurposeRationaleFrameworkReact18.2.0UI frameworkIndustry standard, great ecosystem, concurrent featuresBuild ToolVite5.0.8Development server & bundlerLightning fast HMR, optimized buildsLanguageTypeScript5.3.3Type-safe JavaScriptPrevents runtime errors, better IDE supportUI LibraryTailwind CSS3.4.0Utility-first CSSRapid styling, consistent design systemComponent Libraryshadcn/uilatestPre-built componentsBeautiful, accessible, customizable componentsState ManagementZustand4.4.7Global state managementSimple, performant, TypeScript-friendlyRoutingReact Router6.21.1Client-side routingStandard for React SPAsForm HandlingReact Hook Form7.48.2Form state managementPerformant, minimal re-rendersValidationZod3.22.4Schema validationTypeScript-first, integrates with React Hook FormHTTP ClientAxios1.6.5API communicationInterceptors, better error handling than fetchReal-timeSupabase Realtime2.9.3WebSocket subscriptionsIntegrated with backend, handles reconnectionTablesTanStack Table8.11.2Data tablesHeadless, powerful, works with shadcn/uiChartsRecharts2.10.4Data visualizationBuilt on React, responsive, customizableDate Handlingdate-fns3.2.0Date utilitiesModular, tree-shakeable, timezone supportIconsLucide React0.303.0Icon libraryConsistent with shadcn/ui, tree-shakeableTestingVitest1.2.0Unit testingFast, Vite-native, Jest-compatibleE2E TestingPlaywright1.40.1End-to-end testingCross-browser, reliable, fastDev ToolsReact DevToolslatestDebuggingEssential for React development
Project Structure
plaintextcrm-frontend/
├── public/                      # Static assets
│   ├── favicon.ico
│   └── manifest.json
├── src/
│   ├── components/             # React components
│   │   ├── ui/                # shadcn/ui components
│   │   │   ├── button.tsx
│   │   │   ├── form.tsx
│   │   │   ├── table.tsx
│   │   │   └── ...
│   │   ├── layout/            # Layout components
│   │   │   ├── Header.tsx
│   │   │   ├── Sidebar.tsx
│   │   │   ├── Footer.tsx
│   │   │   └── PageLayout.tsx
│   │   ├── leads/             # Lead management components
│   │   │   ├── LeadList.tsx
│   │   │   ├── LeadForm.tsx
│   │   │   ├── LeadDetails.tsx
│   │   │   └── LeadCard.tsx
│   │   ├── quotes/            # Quote components
│   │   │   ├── QuoteBuilder.tsx
│   │   │   ├── QuotePreview.tsx
│   │   │   ├── QuoteList.tsx
│   │   │   └── PricingTable.tsx
│   │   ├── payments/          # Payment components
│   │   │   ├── PaymentForm.tsx
│   │   │   ├── PaymentHistory.tsx
│   │   │   └── InvoiceView.tsx
│   │   └── shared/            # Shared components
│   │       ├── DataTable.tsx
│   │       ├── LoadingSpinner.tsx
│   │       ├── ErrorBoundary.tsx
│   │       └── ConfirmDialog.tsx
│   ├── pages/                 # Page components (routes)
│   │   ├── Dashboard.tsx
│   │   ├── Leads/
│   │   │   ├── index.tsx
│   │   │   ├── [id].tsx
│   │   │   └── new.tsx
│   │   ├── Quotes/
│   │   │   ├── index.tsx
│   │   │   ├── [id].tsx
│   │   │   └── new.tsx
│   │   ├── Payments/
│   │   ├── Reports/
│   │   └── Settings/
│   ├── hooks/                 # Custom React hooks
│   │   ├── useAuth.ts
│   │   ├── useLeads.ts
│   │   ├── useQuotes.ts
│   │   ├── useRealtime.ts
│   │   ├── useDebounce.ts
│   │   └── useToast.ts
│   ├── services/              # API services
│   │   ├── api.ts            # Axios instance & interceptors
│   │   ├── auth.service.ts
│   │   ├── leads.service.ts
│   │   ├── quotes.service.ts
│   │   ├── payments.service.ts
│   │   └── realtime.service.ts
│   ├── stores/                # Zustand stores
│   │   ├── authStore.ts
│   │   ├── leadStore.ts
│   │   ├── quoteStore.ts
│   │   ├── uiStore.ts
│   │   └── notificationStore.ts
│   ├── types/                 # TypeScript types
│   │   ├── api.types.ts
│   │   ├── lead.types.ts
│   │   ├── quote.types.ts
│   │   ├── payment.types.ts
│   │   └── user.types.ts
│   ├── utils/                 # Utility functions
│   │   ├── constants.ts
│   │   ├── formatters.ts
│   │   ├── validators.ts
│   │   ├── storage.ts
│   │   └── cn.ts            # Class name helper
│   ├── styles/               # Global styles
│   │   ├── globals.css       # Tailwind imports
│   │   └── variables.css     # CSS variables
│   ├── App.tsx               # Root component
│   ├── main.tsx             # Entry point
│   └── vite-env.d.ts        # Vite types
├── tests/                     # Test files
│   ├── unit/
│   ├── integration/
│   └── e2e/
├── .env.example              # Environment variables template
├── .eslintrc.cjs             # ESLint config
├── .prettierrc               # Prettier config
├── index.html                # HTML entry
├── package.json
├── tailwind.config.js        # Tailwind configuration
├── tsconfig.json             # TypeScript config
├── vite.config.ts            # Vite configuration
└── README.md
Component Standards
Component Template
typescript// components/leads/LeadCard.tsx
import { FC, memo } from 'react';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import { formatDate, formatCurrency } from '@/utils/formatters';
import { Lead } from '@/types/lead.types';
import { cn } from '@/utils/cn';

interface LeadCardProps {
  lead: Lead;
  onEdit?: (lead: Lead) => void;
  onDelete?: (id: string) => void;
  className?: string;
}

export const LeadCard: FC<LeadCardProps> = memo(({ 
  lead, 
  onEdit, 
  onDelete,
  className 
}) => {
  const handleEdit = () => {
    onEdit?.(lead);
  };

  const handleDelete = () => {
    onDelete?.(lead.id);
  };

  return (
    <Card className={cn("hover:shadow-lg transition-shadow", className)}>
      <CardHeader>
        <div className="flex items-center justify-between">
          <CardTitle className="text-lg">{lead.companyName}</CardTitle>
          <Badge variant={lead.status === 'qualified' ? 'default' : 'secondary'}>
            {lead.status}
          </Badge>
        </div>
        <CardDescription>
          {lead.contactName} • {lead.contactEmail}
        </CardDescription>
      </CardHeader>
      <CardContent>
        <div className="space-y-2 text-sm">
          <div className="flex justify-between">
            <span className="text-muted-foreground">Value:</span>
            <span className="font-medium">{formatCurrency(lead.estimatedValue)}</span>
          </div>
          <div className="flex justify-between">
            <span className="text-muted-foreground">Created:</span>
            <span>{formatDate(lead.createdAt)}</span>
          </div>
        </div>
        <div className="mt-4 flex gap-2">
          <Button size="sm" variant="outline" onClick={handleEdit}>
            Edit
          </Button>
          <Button size="sm" variant="destructive" onClick={handleDelete}>
            Delete
          </Button>
        </div>
      </CardContent>
    </Card>
  );
});

LeadCard.displayName = 'LeadCard';
Naming Conventions

Components: PascalCase (e.g., LeadCard.tsx, QuoteBuilder.tsx)
Hooks: camelCase with 'use' prefix (e.g., useLeads.ts, useAuth.ts)
Services: camelCase with '.service' suffix (e.g., leads.service.ts)
Stores: camelCase with 'Store' suffix (e.g., leadStore.ts)
Types: PascalCase for interfaces/types (e.g., Lead, Quote)
Utils: camelCase (e.g., formatters.ts, validators.ts)

State Management
Store Structure
plaintextstores/
├── authStore.ts       # Authentication state
├── leadStore.ts       # Lead management state
├── quoteStore.ts      # Quote builder state
├── uiStore.ts         # UI state (modals, sidebars, themes)
└── notificationStore.ts # Toast notifications
State Management Template
typescript// stores/leadStore.ts
import { create } from 'zustand';
import { devtools, persist } from 'zustand/middleware';
import { immer } from 'zustand/middleware/immer';
import { Lead, LeadFilters } from '@/types/lead.types';
import { leadsService } from '@/services/leads.service';

interface LeadState {
  // State
  leads: Lead[];
  selectedLead: Lead | null;
  filters: LeadFilters;
  isLoading: boolean;
  error: string | null;
  
  // Actions
  fetchLeads: () => Promise<void>;
  fetchLeadById: (id: string) => Promise<void>;
  createLead: (data: Partial<Lead>) => Promise<void>;
  updateLead: (id: string, data: Partial<Lead>) => Promise<void>;
  deleteLead: (id: string) => Promise<void>;
  setFilters: (filters: Partial<LeadFilters>) => void;
  clearError: () => void;
  
  // Realtime subscriptions
  subscribeToLeads: () => () => void;
}

export const useLeadStore = create<LeadState>()(
  devtools(
    persist(
      immer((set, get) => ({
        // Initial state
        leads: [],
        selectedLead: null,
        filters: {
          status: 'all',
          source: 'all',
          dateRange: 'all',
          searchTerm: '',
        },
        isLoading: false,
        error: null,

        // Actions
        fetchLeads: async () => {
          set((state) => {
            state.isLoading = true;
            state.error = null;
          });

          try {
            const leads = await leadsService.getLeads(get().filters);
            set((state) => {
              state.leads = leads;
              state.isLoading = false;
            });
          } catch (error) {
            set((state) => {
              state.error = error.message;
              state.isLoading = false;
            });
          }
        },

        fetchLeadById: async (id: string) => {
          set((state) => {
            state.isLoading = true;
          });

          try {
            const lead = await leadsService.getLeadById(id);
            set((state) => {
              state.selectedLead = lead;
              state.isLoading = false;
            });
          } catch (error) {
            set((state) => {
              state.error = error.message;
              state.isLoading = false;
            });
          }
        },

        createLead: async (data: Partial<Lead>) => {
          try {
            const newLead = await leadsService.createLead(data);
            set((state) => {
              state.leads.unshift(newLead);
            });
          } catch (error) {
            set((state) => {
              state.error = error.message;
            });
            throw error;
          }
        },

        updateLead: async (id: string, data: Partial<Lead>) => {
          try {
            const updatedLead = await leadsService.updateLead(id, data);
            set((state) => {
              const index = state.leads.findIndex(lead => lead.id === id);
              if (index !== -1) {
                state.leads[index] = updatedLead;
              }
              if (state.selectedLead?.id === id) {
                state.selectedLead = updatedLead;
              }
            });
          } catch (error) {
            set((state) => {
              state.error = error.message;
            });
            throw error;
          }
        },

        deleteLead: async (id: string) => {
          try {
            await leadsService.deleteLead(id);
            set((state) => {
              state.leads = state.leads.filter(lead => lead.id !== id);
              if (state.selectedLead?.id === id) {
                state.selectedLead = null;
              }
            });
          } catch (error) {
            set((state) => {
              state.error = error.message;
            });
            throw error;
          }
        },

        setFilters: (filters: Partial<LeadFilters>) => {
          set((state) => {
            state.filters = { ...state.filters, ...filters };
          });
          get().fetchLeads();
        },

        clearError: () => {
          set((state) => {
            state.error = null;
          });
        },

        // Realtime subscription
        subscribeToLeads: () => {
          const unsubscribe = leadsService.subscribeToChanges((change) => {
            set((state) => {
              if (change.eventType === 'INSERT') {
                state.leads.unshift(change.new);
              } else if (change.eventType === 'UPDATE') {
                const index = state.leads.findIndex(lead => lead.id === change.new.id);
                if (index !== -1) {
                  state.leads[index] = change.new;
                }
              } else if (change.eventType === 'DELETE') {
                state.leads = state.leads.filter(lead => lead.id !== change.old.id);
              }
            });
          });

          return unsubscribe;
        },
      })),
      {
        name: 'lead-store',
        partialize: (state) => ({ filters: state.filters }), // Only persist filters
      }
    ),
    { name: 'LeadStore' }
  )
);
API Integration
Service Template
typescript// services/leads.service.ts
import { api } from './api';
import { Lead, LeadFilters, CreateLeadDTO, UpdateLeadDTO } from '@/types/lead.types';
import { supabase } from '@/lib/supabase';
import { RealtimeChannel } from '@supabase/supabase-js';

class LeadsService {
  private channel: RealtimeChannel | null = null;

  async getLeads(filters?: LeadFilters): Promise<Lead[]> {
    const { data } = await api.get('/api/v1/leads', { params: filters });
    return data.data;
  }

  async getLeadById(id: string): Promise<Lead> {
    const { data } = await api.get(`/api/v1/leads/${id}`);
    return data.data;
  }

  async createLead(leadData: CreateLeadDTO): Promise<Lead> {
    const { data } = await api.post('/api/v1/leads', leadData);
    return data.data;
  }

  async updateLead(id: string, leadData: UpdateLeadDTO): Promise<Lead> {
    const { data } = await api.patch(`/api/v1/leads/${id}`, leadData);
    return data.data;
  }

  async deleteLead(id: string): Promise<void> {
    await api.delete(`/api/v1/leads/${id}`);
  }

  async convertToQuote(id: string): Promise<{ quoteId: string }> {
    const { data } = await api.post(`/api/v1/leads/${id}/convert`);
    return data.data;
  }

  // Realtime subscriptions
  subscribeToChanges(callback: (change: any) => void): () => void {
    this.channel = supabase
      .channel('leads-changes')
      .on(
        'postgres_changes',
        {
          event: '*',
          schema: 'public',
          table: 'leads',
        },
        callback
      )
      .subscribe();

    return () => {
      if (this.channel) {
        supabase.removeChannel(this.channel);
        this.channel = null;
      }
    };
  }

  // Bulk operations
  async bulkUpdateStatus(ids: string[], status: string): Promise<void> {
    await api.post('/api/v1/leads/bulk/status', { ids, status });
  }

  async exportLeads(filters?: LeadFilters): Promise<Blob> {
    const { data } = await api.get('/api/v1/leads/export', {
      params: filters,
      responseType: 'blob',
    });
    return data;
  }
}

export const leadsService = new LeadsService();
API Client Configuration
typescript// services/api.ts
import axios, { AxiosError, AxiosInstance } from 'axios';
import { useAuthStore } from '@/stores/authStore';
import { useNotificationStore } from '@/stores/notificationStore';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:3000';

// Create axios instance
export const api: AxiosInstance = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor for auth
api.interceptors.request.use(
  (config) => {
    const token = useAuthStore.getState().token;
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    
    // Add correlation ID for tracking
    config.headers['X-Correlation-ID'] = crypto.randomUUID();
    
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor for error handling
api.interceptors.response.use(
  (response) => response,
  async (error: AxiosError) => {
    const { showError } = useNotificationStore.getState();
    
    if (error.response) {
      switch (error.response.status) {
        case 401:
          // Token expired or invalid
          useAuthStore.getState().logout();
          window.location.href = '/login';
          break;
          
        case 403:
          showError('You do not have permission to perform this action');
          break;
          
        case 404:
          showError('The requested resource was not found');
          break;
          
        case 422:
          // Validation error
          const validationErrors = error.response.data?.errors;
          if (validationErrors) {
            const message = Object.values(validationErrors).flat().join(', ');
            showError(message);
          }
          break;
          
        case 500:
          showError('An unexpected error occurred. Please try again later.');
          break;
          
        default:
          showError(error.response.data?.message || 'An error occurred');
      }
    } else if (error.request) {
      showError('Network error. Please check your connection.');
    } else {
      showError('An unexpected error occurred');
    }
    
    return Promise.reject(error);
  }
);

// Helper functions for common requests
export const apiHelpers = {
  setAuthToken: (token: string) => {
    api.defaults.headers.common['Authorization'] = `Bearer ${token}`;
  },
  
  removeAuthToken: () => {
    delete api.defaults.headers.common['Authorization'];
  },
  
  // File upload helper
  uploadFile: async (url: string, file: File, onProgress?: (percent: number) => void) => {
    const formData = new FormData();
    formData.append('file', file);
    
    return api.post(url, formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
      onUploadProgress: (progressEvent) => {
        if (onProgress && progressEvent.total) {
          const percent = Math.round((progressEvent.loaded * 100) / progressEvent.total);
          onProgress(percent);
        }
      },
    });
  },
};
Routing
Route Configuration
typescript// App.tsx
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import { ProtectedRoute } from '@/components/auth/ProtectedRoute';
import { PageLayout } from '@/components/layout/PageLayout';
import { Toaster } from '@/components/ui/toaster';

// Lazy load pages for code splitting
const Dashboard = lazy(() => import('@/pages/Dashboard'));
const LeadsList = lazy(() => import('@/pages/Leads'));
const LeadDetail = lazy(() => import('@/pages/Leads/[id]'));
const LeadNew = lazy(() => import('@/pages/Leads/new'));
const QuotesList = lazy(() => import('@/pages/Quotes'));
const QuoteDetail = lazy(() => import('@/pages/Quotes/[id]'));
const QuoteNew = lazy(() => import('@/pages/Quotes/new'));
const PaymentsList = lazy(() => import('@/pages/Payments'));
const Reports = lazy(() => import('@/pages/Reports'));
const Settings = lazy(() => import('@/pages/Settings'));
const Login = lazy(() => import('@/pages/Login'));
const Register = lazy(() => import('@/pages/Register'));
const NotFound = lazy(() => import('@/pages/404'));

function App() {
  return (
    <BrowserRouter>
      <Suspense fallback={<LoadingScreen />}>
        <Routes>
          {/* Public routes */}
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Register />} />
          
          {/* Protected routes */}
          <Route element={<ProtectedRoute />}>
            <Route element={<PageLayout />}>
              <Route path="/" element={<Navigate to="/dashboard" replace />} />
              <Route path="/dashboard" element={<Dashboard />} />
              
              {/* Leads */}
              <Route path="/leads" element={<LeadsList />} />
              <Route path="/leads/new" element={<LeadNew />} />
              <Route path="/leads/:id" element={<LeadDetail />} />
              
              {/* Quotes */}
              <Route path="/quotes" element={<QuotesList />} />
              <Route path="/quotes/new" element={<QuoteNew />} />
              <Route path="/quotes/:id" element={<QuoteDetail />} />
              
              {/* Payments */}
              <Route path="/payments" element={<PaymentsList />} />
              
              {/* Reports */}
              <Route path="/reports" element={<Reports />} />
              
              {/* Settings */}
              <Route path="/settings/*" element={<Settings />} />
            </Route>
          </Route>
          
          {/* 404 */}
          <Route path="*" element={<NotFound />} />
        </Routes>
      </Suspense>
      <Toaster />
    </BrowserRouter>
  );
}

// Protected Route Component
export const ProtectedRoute: FC = () => {
  const { isAuthenticated, isLoading } = useAuthStore();
  const location = useLocation();

  if (isLoading) {
    return <LoadingScreen />;
  }

  if (!isAuthenticated) {
    return <Navigate to="/login" state={{ from: location }} replace />;
  }

  return <Outlet />;
};
Styling Guidelines
Styling Approach
Using Tailwind CSS with shadcn/ui components provides a consistent design system. Custom styling follows these patterns:

Utility-first: Use Tailwind classes for styling
Component variants: Use shadcn/ui's variant system
Custom properties: CSS variables for theming
No CSS-in-JS: Keep styles in classes for performance

Global Theme Variables
css/* styles/globals.css */
@tailwind base;
@tailwind components;
@tailwind utilities;

@layer base {
  :root {
    --background: 0 0% 100%;
    --foreground: 222.2 84% 4.9%;
    
    --muted: 210 40% 96.1%;
    --muted-foreground: 215.4 16.3% 46.9%;
    
    --popover: 0 0% 100%;
    --popover-foreground: 222.2 84% 4.9%;
    
    --card: 0 0% 100%;
    --card-foreground: 222.2 84% 4.9%;
    
    --border: 214.3 31.8% 91.4%;
    --input: 214.3 31.8% 91.4%;
    
    --primary: 222.2 47.4% 11.2%;
    --primary-foreground: 210 40% 98%;
    
    --secondary: 210 40% 96.1%;
    --secondary-foreground: 222.2 47.4% 11.2%;
    
    --accent: 210 40% 96.1%;
    --accent-foreground: 222.2 47.4% 11.2%;
    
    --destructive: 0 84.2% 60.2%;
    --destructive-foreground: 210 40% 98%;
    
    --ring: 215 20.2% 65.1%;
    
    --radius: 0.5rem;
    
    /* Custom CRM theme colors */
    --success: 142 71% 45%;
    --success-foreground: 0 0% 100%;
    
    --warning: 38 92% 50%;
    --warning-foreground: 0 0% 100%;
    
    --info: 217 91% 60%;
    --info-foreground: 0 0% 100%;
  }
  
  .dark {
    --background: 222.2 84% 4.9%;
    --foreground: 210 40% 98%;
    
    /* ... dark mode variables ... */
  }
}

@layer utilities {
  /* Custom utilities */
  .animate-in {
    animation: animate-in 0.5s ease-out;
  }
  
  .data-table-row-selected {
    @apply bg-muted;
  }
  
  .form-error {
    @apply text-sm text-destructive mt-1;
  }
}
Testing Requirements
Component Test Template
typescript// components/leads/__tests__/LeadCard.spec.tsx
import { render, screen, fireEvent } from '@testing-library/react';
import { vi } from 'vitest';
import { LeadCard } from '../LeadCard';
import { mockLead } from '@/tests/fixtures/leads';

describe('LeadCard', () => {
  const defaultProps = {
    lead: mockLead,
    onEdit: vi.fn(),
    onDelete: vi.fn(),
  };

  beforeEach(() => {
    vi.clearAllMocks();
  });

  it('renders lead information correctly', () => {
    render(<LeadCard {...defaultProps} />);
    
    expect(screen.getByText(mockLead.companyName)).toBeInTheDocument();
    expect(screen.getByText(mockLead.contactName)).toBeInTheDocument();
    expect(screen.getByText(mockLead.status)).toBeInTheDocument();
  });

  it('displays formatted currency value', () => {
    render(<LeadCard {...defaultProps} />);
    
    expect(screen.getByText('$10,000.00')).toBeInTheDocument();
  });

  it('calls onEdit when edit button is clicked', () => {
    render(<LeadCard {...defaultProps} />);
    
    const editButton = screen.getByText('Edit');
    fireEvent.click(editButton);
    
    expect(defaultProps.onEdit).toHaveBeenCalledWith(mockLead);
    expect(defaultProps.onEdit).toHaveBeenCalledTimes(1);
  });

  it('calls onDelete when delete button is clicked', () => {
    render(<LeadCard {...defaultProps} />);
    
    const deleteButton = screen.getByText('Delete');
    fireEvent.click(deleteButton);
    
    expect(defaultProps.onDelete).toHaveBeenCalledWith(mockLead.id);
    expect(defaultProps.onDelete).toHaveBeenCalledTimes(1);
  });

  it('applies custom className', () => {
    const { container } = render(
      <LeadCard {...defaultProps} className="custom-class" />
    );
    
    const card = container.firstChild;
    expect(card).toHaveClass('custom-class');
  });

  it('handles missing callbacks gracefully', () => {
    render(<LeadCard lead={mockLead} />);
    
    const editButton = screen.getByText('Edit');
    const deleteButton = screen.getByText('Delete');
    
    expect(() => fireEvent.click(editButton)).not.toThrow();
    expect(() => fireEvent.click(deleteButton)).not.toThrow();
  });
});
Testing Best Practices

Unit Tests: Test individual components in isolation
Integration Tests: Test component interactions
E2E Tests: Test critical user flows (using Cypress/Playwright)
Coverage Goals: Aim for 80% code coverage
Test Structure: Arrange-Act-Assert pattern
Mock External Dependencies: API calls, routing, state management

Environment Configuration
bash# .env.example
# API Configuration
VITE_API_BASE_URL=http://localhost:3000
VITE_API_TIMEOUT=30000

# Supabase Configuration
VITE_SUPABASE_URL=https://your-project.supabase.co
VITE_SUPABASE_ANON_KEY=your-anon-key

# Feature Flags
VITE_ENABLE_ANALYTICS=true
VITE_ENABLE_SENTRY=true
VITE_ENABLE_MOCK_API=false

# Third-party Services
VITE_STRIPE_PUBLIC_KEY=pk_test_...
VITE_GOOGLE_MAPS_API_KEY=...
VITE_INTERCOM_APP_ID=...

# Environment
VITE_APP_ENV=development
VITE_APP_VERSION=1.0.0
Frontend Developer Standards
Critical Coding Rules

Always use TypeScript strict mode - No implicit any types
Component composition over inheritance - Use hooks and composition patterns
Error boundaries for all routes - Prevent full app crashes
Loading states for all async operations - Never leave users guessing
Optimistic UI updates - Update UI before API confirms (with rollback)
Accessibility first - All interactive elements must be keyboard accessible
Mobile-first responsive design - Design for mobile, enhance for desktop
Memoize expensive computations - Use useMemo and useCallback appropriately
Virtualize large lists - Use TanStack Virtual for lists > 100 items
Lazy load routes and heavy components - Use React.lazy and Suspense

Quick Reference
Common Commands:
bash# Development
npm run dev          # Start dev server (Vite)
npm run build        # Build for production
npm run preview      # Preview production build
npm run lint         # Run ESLint
npm run type-check   # Run TypeScript compiler
npm run test         # Run unit tests
npm run test:e2e     # Run E2E tests

# Code Generation
npm run generate:component  # Generate new component
npm run generate:page      # Generate new page
npm run generate:service   # Generate new service
Key Import Patterns:
typescript// UI Components (shadcn/ui)
import { Button } from '@/components/ui/button';

// Custom Components
import { LeadCard } from '@/components/leads/LeadCard';

// Hooks
import { useLeads } from '@/hooks/useLeads';

// Services
import { leadsService } from '@/services/leads.service';

// Stores
import { useLeadStore } from '@/stores/leadStore';

// Types
import type { Lead } from '@/types/lead.types';

// Utils
import { cn } from '@/utils/cn';
File Naming Conventions:

Components: PascalCase.tsx
Hooks: camelCase.ts starting with 'use'
Services: camelCase.service.ts
Types: camelCase.types.ts
Tests: ComponentName.spec.tsx

Project-Specific Patterns:

All forms use React Hook Form + Zod
All data tables use TanStack Table
All modals use shadcn/ui Dialog
All notifications use toast from useToast hook
All dates formatted with date-fns