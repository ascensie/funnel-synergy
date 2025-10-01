# Zenyu Extensions

Zenyu Extensions for Dutch Market - Custom Frappe app for Dutch SMB/ZZP features.

## Features

### Dutch Market Integration
- **KvK Integration**: Automatic company data fetching from Chamber of Commerce API
- **Dutch Invoicing**: Compliant invoice templates with proper Dutch formatting
- **BTW Calculations**: Support for 0%, 9%, and 21% VAT rates
- **Dutch Number Formatting**: €1.234,56 formatting throughout

### Payment Integration
- **iDEAL**: Integration via Mollie/Stripe
- **Bancontact**: Belgian payment method support
- **Payment Links**: Generate secure payment links for invoices

### Custom DocTypes
- `KvK Organization`: Extended organization info with KvK data
- `Dutch Quote`: Quote with Dutch formatting and BTW
- `Dutch Invoice`: Invoice with Dutch layout
- `Payment Link`: Payment link generation and tracking

## Installation

```bash
bench get-app https://github.com/zenyu/zenyu_extensions
bench --site sitename install-app zenyu_extensions
```

## Configuration

Set the following in `site_config.json`:

```json
{
  "kvk_api_key": "your_kvk_api_key",
  "mollie_api_key": "your_mollie_api_key"
}
```

## License

MIT
