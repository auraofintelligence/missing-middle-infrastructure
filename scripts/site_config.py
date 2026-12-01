"""Shared publication identity with the confirmed public Worker as the default."""
import os
from urllib.parse import urlsplit

SITE_TITLE = 'Missing Middle Infrastructure'
REPO = 'https://github.com/auraofintelligence/missing-middle-infrastructure'
EDITION = '2.0'
DISPLAY_DATE = '27 November 2026'
PUBLISHED_ON = '2026-11-27'

def publication_base(value):
    value = value.strip()
    if not value:
        return ''
    parsed = urlsplit(value)
    if (parsed.scheme != 'https' or not parsed.hostname or parsed.username or
            parsed.password or parsed.query or parsed.fragment or
            any(char.isspace() for char in value)):
        raise ValueError('SITE_URL must be a confirmed HTTPS site address without credentials, query or fragment.')
    return value.rstrip('/') + '/'

CONFIRMED_SITE_URL = 'https://missing-middle-infrastructure.auraofintelligence.workers.dev/'
BASE = publication_base(os.environ.get('SITE_URL') or CONFIRMED_SITE_URL)

def document_link(path):
    return BASE + path if BASE else REPO + '/blob/main/' + path
