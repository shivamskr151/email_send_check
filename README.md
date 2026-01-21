# Email Send Check

A lightweight Python script to test GoDaddy SMTP credentials and verify email sending functionality. This tool helps you quickly validate your SMTP configuration without external dependencies.

## Features

- ✅ **Zero Dependencies** - Uses only Python standard library
- ✅ **Flexible Configuration** - Supports environment variables, `.env` files, and command-line arguments
- ✅ **Multiple SSL/TLS Options** - Supports both STARTTLS (port 587) and SMTPS (port 465)
- ✅ **Customizable** - Override subject, body, host, port, and SSL settings
- ✅ **Lightweight** - No external packages required

## Requirements

- Python 3.6 or higher
- GoDaddy SMTP credentials (username, password, and sender email)

## Installation

1. Clone this repository:
```bash
git clone https://github.com/shivamskr151/email_send_check.git
cd email_send_check
```

2. No additional packages needed! The script uses only Python's standard library.

## Configuration

### Option 1: Environment Variables

Set the following environment variables:

```bash
export MAIL_GODADDY_USERNAME="your-username"
export MAIL_GODADDY_PASSWORD="your-password"
export MAIL_GODADDY_FROM_EMAIL="sender@yourdomain.com"
```

### Option 2: .env File

Create a `.env` file in the project directory:

```env
MAIL_GODADDY_USERNAME=your-username
MAIL_GODADDY_PASSWORD=your-password
MAIL_GODADDY_FROM_EMAIL=sender@yourdomain.com

# Optional: Override default SMTP settings
MAIL_HOST=smtpout.secureserver.net
MAIL_PORT=587
MAIL_SSL=false
```

**⚠️ Security Note:** Add `.env` to your `.gitignore` file to prevent committing sensitive credentials.

## Usage

### Basic Usage

Send a test email with default settings:

```bash
python3 smtp_test.py --to recipient@example.com
```

### Custom Subject and Body

```bash
python3 smtp_test.py --to recipient@example.com \
  --subject "Test Email" \
  --body "This is a custom test message"
```

### Using SSL/TLS (Port 465)

```bash
python3 smtp_test.py --to recipient@example.com --ssl
```

### Custom SMTP Host and Port

```bash
python3 smtp_test.py --to recipient@example.com \
  --host smtpout.secureserver.net \
  --port 465 \
  --ssl
```

### Custom .env File Location

```bash
python3 smtp_test.py --to recipient@example.com \
  --env-file /path/to/custom/.env
```

## Command-Line Options

| Option | Description | Required | Default |
|--------|-------------|----------|---------|
| `--to` | Recipient email address | ✅ Yes | - |
| `--subject` | Email subject line | ❌ No | "GoDaddy SMTP test" |
| `--body` | Email body text | ❌ No | "If you received this, GoDaddy SMTP credentials are working." |
| `--host` | SMTP server hostname | ❌ No | `smtpout.secureserver.net` |
| `--port` | SMTP server port | ❌ No | `587` |
| `--ssl` | Use SMTPS/implicit TLS (port 465) | ❌ No | `false` (uses STARTTLS) |
| `--no-ssl` | Force STARTTLS even if env suggests SSL | ❌ No | - |
| `--env-file` | Path to .env file | ❌ No | `.env` |

## Environment Variables

### Required Variables

- `MAIL_GODADDY_USERNAME` - Your GoDaddy SMTP username
- `MAIL_GODADDY_PASSWORD` - Your GoDaddy SMTP password
- `MAIL_GODADDY_FROM_EMAIL` - The sender email address (defaults to username if not set)

### Optional Variables

- `MAIL_HOST` - SMTP server hostname (default: `smtpout.secureserver.net`)
- `MAIL_PORT` - SMTP server port (default: `587`)
- `MAIL_SSL` - Use SSL/TLS (`true`/`false`, `1`/`0`, `yes`/`no`, `on`/`off`) (default: `false`)

## Configuration Precedence

Settings are resolved in the following order (highest to lowest priority):

1. **Command-line arguments** (`--host`, `--port`, `--ssl`)
2. **Environment variables** (`MAIL_HOST`, `MAIL_PORT`, `MAIL_SSL`)
3. **Default values** (host: `smtpout.secureserver.net`, port: `587`, ssl: `false`)

## Examples

### Example 1: Quick Test

```bash
python3 smtp_test.py --to test@example.com
```

### Example 2: Full Customization

```bash
python3 smtp_test.py \
  --to customer@example.com \
  --subject "Welcome to Our Service" \
  --body "Thank you for signing up!" \
  --host smtpout.secureserver.net \
  --port 587
```

### Example 3: Using SSL (Port 465)

```bash
python3 smtp_test.py \
  --to test@example.com \
  --ssl \
  --port 465
```

## Troubleshooting

### Error: "Set MAIL_GODADDY_USERNAME, MAIL_GODADDY_PASSWORD, and MAIL_GODADDY_FROM_EMAIL"

**Solution:** Ensure all required environment variables are set or included in your `.env` file.

### Error: Connection timeout or refused

**Possible causes:**
- Incorrect SMTP host or port
- Firewall blocking SMTP connections
- Wrong SSL/TLS configuration

**Solutions:**
- Verify GoDaddy SMTP settings
- Try port 587 with STARTTLS (default)
- Try port 465 with `--ssl` flag
- Check firewall/network settings

### Error: Authentication failed

**Possible causes:**
- Incorrect username or password
- Account not configured for SMTP access

**Solutions:**
- Double-check credentials in GoDaddy account settings
- Ensure SMTP access is enabled for your account
- Verify the sender email matches your domain

## GoDaddy SMTP Settings

Default configuration:
- **Host:** `smtpout.secureserver.net`
- **Port (STARTTLS):** `587` (default)
- **Port (SSL/TLS):** `465`
- **Security:** STARTTLS or SSL/TLS

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available for use.

## Support

For issues related to:
- **Script functionality:** Open an issue on GitHub
- **GoDaddy SMTP settings:** Contact GoDaddy support
- **Email delivery:** Check GoDaddy email configuration

---

Made with ❤️ for testing GoDaddy SMTP credentials
