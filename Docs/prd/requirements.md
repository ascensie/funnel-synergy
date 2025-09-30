# Requirements

## Functional

FR1: The system shall provide a visual deals pipeline with drag-and-drop functionality to manage leads through customizable stages from initial contact to closed sale.
FR2: The system shall unify incoming leads from multiple sources (email, web forms, social media, Google ads) into a single inbox with automatic source tracking.
FR3: The system shall enable contact import via CSV/Excel with automatic KvK (Chamber of Commerce) number validation and business data enrichment.
FR4: The system shall track all customer interactions including email opens, website visits, and communication history across all channels in a unified timeline view.
FR5: The system shall generate professional multi-page quotes using customizable templates with automatic Dutch number formatting (€1.234,56) and company branding.
FR6: The system shall create hosted payment pages with iDEAL and Bancontact integration for direct quote-to-payment conversion.
FR7: The system shall automatically calculate BTW (VAT) with correct rates and generate tax-compliant invoices linked to quotes.
FR8: The system shall send automated follow-up emails for quotes after configurable time periods with customizable Dutch-language templates.
FR9: The system shall trigger automated payment reminders and thank you messages based on payment status.
FR10: The system shall track revenue per contact and maintain a complete financial history for each customer.
FR11: The system shall provide basic workflow automation for common tasks like lead assignment, status updates, and email sequences.
FR12: The system shall export financial data in formats compatible with Dutch bookkeeping software (Exact, Twinfield, Snelstart).

## Non Functional

NFR1: The system shall maintain 99.9% uptime excluding scheduled maintenance windows.
NFR2: All page loads shall complete within 3 seconds on standard broadband connections.
NFR3: API response times shall not exceed 200ms for 95% of requests under normal load.
NFR4: The system shall be fully GDPR/AVG compliant with data residency in EU data centers.
NFR5: All financial calculations shall be accurate to €0.01 with proper rounding for Dutch tax requirements.
NFR6: The user interface shall be available in both Dutch and English languages.
NFR7: The system shall support 10,000 concurrent users without performance degradation.
NFR8: All sensitive data shall be encrypted at rest (AES-256) and in transit (TLS 1.3).
NFR9: The system shall maintain audit logs for all financial transactions for 7 years per Dutch requirements.
NFR10: The platform shall be accessible on mobile devices through responsive web design.
NFR11: Password requirements shall enforce minimum 12 characters with complexity rules.
NFR12: The system shall integrate with iDEAL/Bancontact APIs with automatic failover to backup payment provider.
NFR13: The system shall handle up to 10,000 transactions per day during peak periods.
NFR14: Customer personal data shall be retained for 3 years after last activity per GDPR requirements.
NFR15: Email history shall be retained for 2 years with option for customer data export.
NFR16: System backups shall run daily with 30-day retention and <4 hour recovery time objective (RTO).
NFR17: The system shall maintain 99.99% data durability with point-in-time recovery capability.
