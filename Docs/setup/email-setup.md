# Email Setup with MailerSend

Zenyu uses MailerSend for sending transactional emails like team invitations, quotes, and payment notifications.

## Setup Instructions

### 1. Create a MailerSend Account

1. Sign up at [MailerSend](https://www.mailersend.com/)
2. Verify your email address
3. Add and verify your sending domain

### 2. Get Your API Key

1. Go to **API Tokens** in the MailerSend dashboard
2. Create a new API token with the following permissions:
   - `email_send` - Required for sending emails
   - `domains_read` - Optional, for domain verification status
3. Copy the API key

### 3. Configure Environment Variables

Add the following to your `.env.local` file:

```env
# MailerSend
MAILERSEND_API_KEY=your_api_key_here
MAILERSEND_FROM_EMAIL=noreply@yourdomain.com
```

### 4. Verify Your Domain

1. In MailerSend dashboard, go to **Domains**
2. Add your domain (e.g., `zenyu.nl`)
3. Add the required DNS records:
   - SPF record
   - DKIM records
   - Optional: DMARC record for better deliverability

### 5. Test Your Setup

Run the test script to verify your configuration:

```bash
# Set your environment variables first
export MAILERSEND_API_KEY=your_api_key_here
export MAILERSEND_FROM_EMAIL=noreply@yourdomain.com

# Run the test
node scripts/test-mailersend.js
```

## Email Templates

Zenyu currently sends the following emails:

### Team Invitation Email
- **Trigger**: When an admin invites a new team member
- **Template**: Inline HTML in `/apps/web/src/lib/email/send-invitation.ts`
- **Variables**:
  - `inviterName`: Name of the person sending the invitation
  - `organizationName`: Company name
  - `role`: User role (Admin, User, Read-only)
  - `inviteLink`: Registration link with pre-filled data

### Future Email Templates
- Quote emails
- Payment reminders
- Invoice emails
- Password reset emails

## Development Tips

1. **Use MailerSend Sandbox**: For development, use MailerSend's sandbox mode to avoid sending real emails
2. **Check Email Activity**: Monitor sent emails in the MailerSend dashboard under **Activity**
3. **Handle Errors**: Always wrap email sending in try-catch blocks
4. **Rate Limits**: MailerSend has rate limits - check their documentation for current limits

## Troubleshooting

### Common Issues

1. **"Failed to send invitation email"**
   - Check if your API key is correctly set
   - Verify your domain is verified in MailerSend
   - Check the MailerSend dashboard for error details

2. **Emails not being delivered**
   - Check spam folders
   - Verify DNS records are correctly configured
   - Check MailerSend's Activity log for delivery status

3. **403 Forbidden errors**
   - Ensure your API key has the correct permissions
   - Check if your account is active and not suspended

## Migration from Resend

We recently migrated from Resend to MailerSend. The main changes:

1. **API Client**: `Resend` → `MailerSend`
2. **Email Parameters**: Different API structure
3. **Environment Variables**: `RESEND_API_KEY` → `MAILERSEND_API_KEY`
4. **Response Format**: Different response structure

All email sending code has been updated to use MailerSend's API.