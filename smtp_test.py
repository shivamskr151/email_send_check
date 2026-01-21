#!/usr/bin/env python3
"""
Quick SMTP sanity check for GoDaddy.

Usage:
  python3 smtp_test.py --to you@example.com

Environment variables used:
  MAIL_GODADDY_USERNAME
  MAIL_GODADDY_PASSWORD
  MAIL_GODADDY_FROM_EMAIL
  MAIL_HOST (optional, overrides default host)
  MAIL_PORT (optional, overrides default port)
  MAIL_SSL  (optional, "true/false" to use implicit TLS)
Optional flags:
  --subject "Custom subject"
  --body "Custom body"
  --host smtpout.secureserver.net
  --port 465
  --ssl (use SMTPS instead of STARTTLS)
  --env-file path/to/.env
"""

from __future__ import annotations

import argparse
import os
import smtplib
from pathlib import Path
from email.message import EmailMessage


DEFAULT_HOST = "smtpout.secureserver.net"
DEFAULT_PORT = 587  # STARTTLS


def load_env_file(env_path: str | None) -> None:
    """Lightweight .env loader (no external deps)."""
    path = Path(env_path or ".env")
    if not path.exists():
        return

    for line in path.read_text().splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or "=" not in stripped:
            continue
        key, value = stripped.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        # Do not override if already set in the real environment.
        os.environ.setdefault(key, value)


def build_message(sender: str, recipient: str, subject: str, body: str) -> EmailMessage:
    msg = EmailMessage()
    msg["From"] = sender
    msg["To"] = recipient
    msg["Subject"] = subject
    msg.set_content(body)
    return msg


def send_email(
    recipient: str,
    subject: str,
    body: str,
    host: str,
    port: int,
    use_ssl: bool,
) -> None:
    username = os.environ.get("MAIL_GODADDY_USERNAME")
    password = os.environ.get("MAIL_GODADDY_PASSWORD")
    sender = os.environ.get("MAIL_GODADDY_FROM_EMAIL") or username

    if not username or not password or not sender:
        raise SystemExit(
            "Set MAIL_GODADDY_USERNAME, MAIL_GODADDY_PASSWORD, and MAIL_GODADDY_FROM_EMAIL"
        )

    msg = build_message(sender, recipient, subject, body)

    if use_ssl:
        with smtplib.SMTP_SSL(host, port, timeout=20) as smtp:
            smtp.login(username, password)
            smtp.send_message(msg)
    else:
        with smtplib.SMTP(host, port, timeout=20) as smtp:
            smtp.starttls()
            smtp.login(username, password)
            smtp.send_message(msg)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Send a test email via GoDaddy SMTP.")
    parser.add_argument("--to", required=True, help="Recipient email address")
    parser.add_argument("--subject", default="GoDaddy SMTP test", help="Email subject")
    parser.add_argument(
        "--body",
        default="If you received this, GoDaddy SMTP credentials are working.",
        help="Email body text",
    )
    parser.add_argument("--host", help="SMTP host (overrides env/default)")
    parser.add_argument("--port", type=int, help="SMTP port (overrides env/default)")
    parser.add_argument(
        "--ssl",
        action="store_true",
        dest="ssl",
        help="Use SMTPS/implicit TLS (e.g., port 465). Default is STARTTLS unless env/flag forces SSL.",
    )
    parser.add_argument(
        "--no-ssl",
        action="store_false",
        dest="ssl",
        help="Force STARTTLS even if env suggests SSL.",
    )
    parser.set_defaults(ssl=None)
    parser.add_argument(
        "--env-file",
        default=".env",
        help="Path to .env file (defaults to .env in current directory).",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    # Load .env before reading environment variables
    load_env_file(args.env_file)

    # Resolve host/port/ssl precedence: CLI > env > defaults
    host = args.host or os.environ.get("MAIL_HOST") or DEFAULT_HOST
    port_env = os.environ.get("MAIL_PORT")
    port = args.port if args.port is not None else int(port_env) if port_env else DEFAULT_PORT

    def env_bool(key: str, default: bool) -> bool:
        val = os.environ.get(key)
        if val is None:
            return default
        return val.strip().lower() in {"1", "true", "yes", "on"}

    use_ssl = args.ssl if args.ssl is not None else env_bool("MAIL_SSL", False)

    send_email(args.to, args.subject, args.body, host, port, use_ssl)
    print(f"Test email sent successfully via {host}:{port} (ssl={use_ssl}).")


if __name__ == "__main__":
    main()
