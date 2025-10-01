# Epic 1: Foundation & Frappe Setup

## Epic Goal

Create custom Funnel Synergy app within Frappe Framework, leveraging Frappe CRM (already installed) and setting up project structure for custom Dutch accounting module and external integrations. This foundation enables all subsequent development while building on proven Frappe infrastructure.

## Dependencies

- Frappe Framework 15.x installed
- Frappe CRM already installed
- ERPNext already installed
- Frappe Builder already installed
- Development environment with Python 3.10+, MariaDB 10.6+, Redis

## Story 1.1: Custom Frappe App Creation

**As a** developer,
**I want to** create the custom "funnel_synergy" Frappe app,
**so that** we have a dedicated workspace for custom DocTypes and integrations.

### Acceptance Criteria

- [ ] Custom Frappe app created: `bench new-app funnel_synergy`
- [ ] App installed on site: `bench --site [site] install-app funnel_synergy`
- [ ] Folder structure created in frappe-bench/apps/funnel_synergy/:
  - accounting/ - Custom Dutch accounting module
  - integrations/ - External API integrations (Cal.com, Listmonk, etc.)
  - templates/ - Email and PDF templates
  - public/ - CSS and JavaScript assets
- [ ] Git repository initialized for funnel_synergy app
- [ ] hooks.py configured for app initialization
- [ ] requirements.txt with dependencies (mollie, requests, etc.)
- [ ] Development site accessible at localhost:8000

### Technical Notes

```bash
# Create app
cd frappe-bench
bench new-app funnel_synergy

# Install on site
bench --site [your-site] install-app funnel_synergy

# Start development server
bench start
```

### Definition of Done

- App appears in bench apps list
- App is installed and enabled on site
- Project structure follows Frappe conventions
- Development server runs without errors

---

## Story 1.2: Frappe CRM Configuration

**As a** developer,
**I want to** configure Frappe CRM for Dutch business requirements,
**so that** it aligns with local market needs.

### Acceptance Criteria

- [ ] Frappe CRM already installed and accessible
- [ ] Custom fields added to CRM Contact DocType:
  - kvk_number (Data, 8 digits)
  - btw_number (Data)
  - company_legal_name (Data)
  - iban (Data)
  - ideal_customer (Check)
- [ ] Custom CRM stages configured in Dutch:
  - Nieuw Lead
  - Contact Gemaakt
  - Offerte Verstuurd
  - In Onderhandeling
  - Gewonnen / Verloren
- [ ] CRM Activity types in Dutch
- [ ] Phone number validation for Dutch format (+31)
- [ ] Email templates created in Dutch

### Technical Notes

```python
# Add custom fields via Custom Field DocType or directly in code
# frappe-bench/apps/funnel_synergy/funnel_synergy/hooks.py

fixtures = [
    {
        "doctype": "Custom Field",
        "filters": [["name", "in", [
            "Contact-kvk_number",
            "Contact-btw_number",
            "Contact-company_legal_name",
            "Contact-iban",
            "Contact-ideal_customer"
        ]]]
    }
]
```

### Definition of Done

- Custom fields visible in CRM Contact form
- CRM pipeline shows Dutch stage names
- Phone validation rejects invalid Dutch numbers
- Email templates use Dutch language

---

## Story 1.3: Authentication & User Management

**As a** business owner,
**I want to** register and login to Funnel Synergy,
**so that** I can access my business management tools securely.

### Acceptance Criteria

- [ ] Frappe's built-in authentication system configured
- [ ] Login page customized with Funnel Synergy branding
- [ ] User registration with email verification
- [ ] Password reset functionality (Frappe default)
- [ ] Dutch error messages for all auth states
- [ ] Multi-factor authentication (2FA) option enabled
- [ ] User roles configured:
  - Organization Admin
  - Sales User
  - Accountant (read-only invoicing)
- [ ] Session management via Frappe sessions

### Technical Notes

Frappe provides authentication out of the box. Customization needed:
- Custom login page template
- Dutch translation strings
- Role permissions configuration

### Definition of Done

- Users can register and login successfully
- Email verification works
- All error messages display in Dutch
- Roles properly restrict access

---

## Story 1.4: Organization Setup & Multi-tenancy

**As a** business owner,
**I want to** set up my organization profile,
**so that** all data is isolated and branded for my company.

### Acceptance Criteria

- [ ] Organization DocType created with fields:
  - Organization name
  - KvK number (unique, validated)
  - BTW number
  - Address fields
  - Logo (file upload)
  - Primary color (for branding)
- [ ] Organization onboarding wizard after first login
- [ ] KVK API integration for auto-complete company details
- [ ] Multi-tenancy via Frappe's row-level security
- [ ] All DocTypes link to organization
- [ ] User invitation system within organization
- [ ] Dutch email templates for user invitations

### Technical Notes

```python
# Organization DocType schema
{
    "doctype": "Organization",
    "fields": [
        {"fieldname": "organization_name", "fieldtype": "Data", "reqd": 1},
        {"fieldname": "kvk_number", "fieldtype": "Data", "unique": 1, "length": 8},
        {"fieldname": "btw_number", "fieldtype": "Data"},
        {"fieldname": "street", "fieldtype": "Data"},
        {"fieldname": "city", "fieldtype": "Data"},
        {"fieldname": "postal_code", "fieldtype": "Data"},
        {"fieldname": "logo", "fieldtype": "Attach Image"},
        {"fieldname": "primary_color", "fieldtype": "Color"}
    ],
    "permissions": [
        {
            "role": "Organization Admin",
            "read": 1, "write": 1, "create": 1
        }
    ]
}
```

### KVK API Integration

```python
import requests

def fetch_kvk_data(kvk_number):
    """Fetch company data from KVK API"""
    api_key = frappe.conf.kvk_api_key
    url = f"https://api.kvk.nl/api/v1/basisprofielen/{kvk_number}"

    response = requests.get(url, headers={"apikey": api_key})

    if response.status_code == 200:
        data = response.json()
        return {
            "company_name": data.get("naam"),
            "street": data.get("adres", {}).get("straatnaam"),
            "city": data.get("adres", {}).get("plaats"),
            "postal_code": data.get("adres", {}).get("postcode")
        }
    return {}
```

### Definition of Done

- Organization DocType created and working
- KVK API successfully fetches company data
- Multi-tenancy properly isolates data
- User can invite team members

---

## Story 1.5: Basic Navigation & Layout

**As a** user,
**I want to** intuitive navigation and a clean layout,
**so that** I can easily access all Funnel Synergy features.

### Acceptance Criteria

- [ ] Frappe's desk interface customized with Funnel Synergy branding
- [ ] Main workspace configured with modules:
  - CRM (Frappe CRM)
  - Offertes (Quotes - custom)
  - Facturen (Invoices - custom)
  - Dashboard
  - Instellingen (Settings)
- [ ] Frappe's responsive layout works on mobile
- [ ] Custom homepage/dashboard created
- [ ] Dutch language set as default
- [ ] Frappe's built-in user menu for profile/logout
- [ ] Organization switcher for users in multiple orgs
- [ ] Consistent color scheme matching organization branding

### Technical Notes

Customize workspace via:
- Workspace DocType configuration
- Custom CSS in public/css/
- Translation files for Dutch

### Definition of Done

- Navigation shows all required modules
- Interface displays in Dutch
- Mobile responsive design works
- Branding matches organization colors

---

## Epic Success Criteria

- [ ] Custom Funnel Synergy app created and installed
- [ ] Frappe CRM configured with Dutch fields and stages
- [ ] Authentication and user management working
- [ ] Organization multi-tenancy implemented
- [ ] KVK API integration functional
- [ ] Navigation and branding customized
- [ ] All acceptance criteria met across stories
- [ ] Zero critical bugs in foundation features

## Timeline

**Estimated Duration:** 2-3 weeks

- Week 1: Stories 1.1, 1.2 (App creation, CRM config)
- Week 2: Stories 1.3, 1.4 (Auth, Organization setup)
- Week 3: Story 1.5 (Navigation, polish)

## Risks & Mitigations

| Risk | Impact | Mitigation |
|------|--------|-----------|
| KVK API rate limits | Medium | Cache responses for 30 days |
| Frappe customization complexity | Medium | Follow Frappe best practices, consult docs |
| Multi-tenancy edge cases | High | Thorough testing with multiple organizations |

## References

- [Frappe Framework Documentation](https://frappeframework.com/docs)
- [Frappe CRM GitHub](https://github.com/frappe/crm)
- [KVK API Documentation](https://developers.kvk.nl/)
- [Frappe Custom Fields Guide](https://frappeframework.com/docs/user/en/custom-fields)
