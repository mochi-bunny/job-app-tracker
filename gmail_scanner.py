"""Gmail scanner for job application responses.

Scans inbox for emails from companies you've applied to and classifies them
as: reject, interview, assessment, offer, form, or info.

Setup:
  1. Go to console.cloud.google.com
  2. Create a project (or use an existing one)
  3. Enable the Gmail API
  4. Create OAuth 2.0 credentials (Desktop app)
  5. Download as credentials.json into this directory
  6. Run: python gmail_scanner.py --auth  (one-time browser login)
"""

import argparse
import base64
import json
import re
from datetime import datetime, timedelta
from email.utils import parsedate_to_datetime
from pathlib import Path

BASE_DIR = Path(__file__).parent
CREDENTIALS_FILE = BASE_DIR / 'credentials.json'
TOKEN_FILE = BASE_DIR / 'token.json'
RESPONSES_FILE = BASE_DIR / 'responses.json'

SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

# Classification patterns (order matters — first match wins)
PATTERNS = [
    ('offer', [
        r'pleased to (offer|extend)',
        r'congratulations.*offer',
        r'offer (letter|of employment)',
        r'welcome (to the team|aboard)',
        r'we.?d like to offer you',
    ]),
    ('reject', [
        r'unfortunately',
        r'not (moving|going) forward',
        r'(will not|won.?t) be (moving|proceeding|advancing)',
        r'other candidates',
        r'not selected',
        r'regret to inform',
        r'decided (not )?to (pursue|move forward with) other',
        r'position has been filled',
        r'after careful (consideration|review)',
        r'we (have |will )?(not |un)?(be )?(able to |)(proceed|advance|continue)',
        r'not the right fit',
        r'will not be able to',
        r'your application.*not',
        r'unable to offer',
    ]),
    ('assessment', [
        r'(coding |technical |online )?(assessment|challenge|test|exercise)',
        r'hackerrank',
        r'codility',
        r'codesignal',
        r'leetcode',
        r'take.?home',
        r'complete (the |this |your )?(following |)(assignment|project|task)',
        r'please complete',
        r'timed (assessment|test|challenge)',
    ]),
    ('interview', [
        r'(phone|video|virtual|onsite|on-site|technical|behavioral|final|first|second) (screen|interview|round)',
        r'schedule.{0,30}(interview|call|chat|meeting)',
        r'interview.{0,30}(schedule|invitation|invite)',
        r'like to (schedule|set up|arrange).{0,30}(interview|call|conversation)',
        r'meet with (our |the )?(team|hiring|recruiter)',
        r'next (step|stage|round)',
        r'(recruiter|hiring manager).{0,20}(call|chat|connect)',
        r'calendly',
        r'book.{0,20}(time|slot|meeting)',
    ]),
    ('form', [
        r'(complete|fill|submit).{0,30}(form|application|questionnaire|survey|paperwork)',
        r'background check',
        r'additional (information|documents|details)',
        r'action required',
        r'verify your',
        r'upload.{0,20}(document|transcript|resume|id)',
        r'sign.{0,20}(document|agreement|form|nda)',
        r'docusign',
        r'please (provide|submit|upload|complete)',
    ]),
    ('info', [
        r'(application|submission).{0,20}(received|confirmed|submitted)',
        r'thank you for (applying|your (interest|application))',
        r'we (have |)(received|got) your',
        r'confirmation',
    ]),
]

DEADLINE_PATTERNS = [
    r'(?:by|before|due|deadline|expires?|complete (?:by|before))\s*[:\-]?\s*(\w+ \d{1,2}(?:,?\s*\d{4})?)',
    r'(\d{1,2}/\d{1,2}/\d{2,4})',
    r'(\w+ \d{1,2},?\s*\d{4})\s*(?:at|by|\.|$)',
    r'(\d{4}-\d{2}-\d{2})',
    r'within (\d+)\s*(hour|day|week|business day)',
]


def get_gmail_service():
    """Build and return Gmail API service, refreshing token if needed."""
    try:
        from google.auth.transport.requests import Request
        from google.oauth2.credentials import Credentials
        from googleapiclient.discovery import build
    except ImportError:
        raise SystemExit(
            'Install dependencies:\n'
            '  pip install google-auth google-auth-oauthlib google-api-python-client'
        )

    creds = None
    if TOKEN_FILE.exists():
        creds = Credentials.from_authorized_user_file(str(TOKEN_FILE), SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not CREDENTIALS_FILE.exists():
                raise SystemExit(
                    f'Missing {CREDENTIALS_FILE}\n'
                    'Download OAuth credentials from Google Cloud Console.'
                )
            from google_auth_oauthlib.flow import InstalledAppFlow
            flow = InstalledAppFlow.from_client_secrets_file(str(CREDENTIALS_FILE), SCOPES)
            creds = flow.run_local_server(port=0)
        TOKEN_FILE.write_text(creds.to_json())

    return build('gmail', 'v1', credentials=creds)


def get_companies():
    """Extract company names from outputs.md."""
    outputs = BASE_DIR / 'outputs.md'
    if not outputs.exists():
        return []
    companies = []
    for line in outputs.read_text().splitlines():
        line = line.strip()
        if not line.startswith('|'):
            continue
        cells = [c.strip() for c in line.split('|')[1:-1]]
        if len(cells) < 2:
            continue
        if not re.match(r'\d{4}-\d{2}-\d{2}', cells[0]):
            continue
        company = cells[1].strip()
        if company and company not in companies:
            companies.append(company)
    return companies


def build_company_query(companies, after_date=None):
    """Build Gmail search query to find emails related to applied companies."""
    if not companies:
        return None

    # Build from: queries — group into batches to avoid query length limits
    # Also search subject lines for company names
    parts = []
    for c in companies:
        name = c.lower().replace("'", "").replace(",", "")
        parts.append(f'from:{name}')
        parts.append(f'subject:{name}')

    query = '{' + ' '.join(parts) + '}'

    if after_date:
        query += f' after:{after_date}'

    # Exclude sent mail and drafts
    query += ' -in:sent -in:drafts'

    return query


def classify_email(subject, body_text):
    """Classify an email based on subject + body content."""
    text = (subject + ' ' + body_text).lower()

    for category, patterns in PATTERNS:
        for pat in patterns:
            if re.search(pat, text, re.IGNORECASE):
                return category

    return 'info'


def extract_deadline(body_text):
    """Try to extract a deadline date from email body."""
    for pat in DEADLINE_PATTERNS:
        m = re.search(pat, body_text, re.IGNORECASE)
        if m:
            raw = m.group(1)

            # Handle relative deadlines ("within 3 days")
            if raw.isdigit():
                unit = m.group(2).lower() if m.lastindex >= 2 else 'day'
                n = int(raw)
                if 'hour' in unit:
                    delta = timedelta(hours=n)
                elif 'week' in unit:
                    delta = timedelta(weeks=n)
                else:
                    delta = timedelta(days=n)
                return (datetime.now() + delta).strftime('%Y-%m-%d')

            # Try parsing absolute dates
            for fmt in [
                '%B %d, %Y', '%B %d %Y', '%b %d, %Y', '%b %d %Y',
                '%m/%d/%Y', '%m/%d/%y', '%Y-%m-%d',
                '%B %d', '%b %d',
            ]:
                try:
                    dt = datetime.strptime(raw.strip().rstrip('.'), fmt)
                    if dt.year < 2000:
                        dt = dt.replace(year=datetime.now().year)
                    return dt.strftime('%Y-%m-%d')
                except ValueError:
                    continue

    return None


def extract_body(payload):
    """Recursively extract plain text from a Gmail message payload."""
    parts = []

    if payload.get('mimeType', '').startswith('text/plain'):
        data = payload.get('body', {}).get('data', '')
        if data:
            parts.append(base64.urlsafe_b64decode(data).decode('utf-8', errors='replace'))

    if payload.get('mimeType', '').startswith('text/html') and not parts:
        data = payload.get('body', {}).get('data', '')
        if data:
            html = base64.urlsafe_b64decode(data).decode('utf-8', errors='replace')
            text = re.sub(r'<[^>]+>', ' ', html)
            text = re.sub(r'\s+', ' ', text)
            parts.append(text[:5000])

    for part in payload.get('parts', []):
        parts.extend([extract_body(part)])

    return ' '.join(p for p in parts if p)[:5000]


def get_header(headers, name):
    """Get a header value by name."""
    for h in headers:
        if h['name'].lower() == name.lower():
            return h['value']
    return ''


def match_company(sender, subject, companies):
    """Match an email to one of the applied companies."""
    sender_lower = sender.lower()
    subject_lower = subject.lower()

    for company in companies:
        name = company.lower()
        # Check variations: full name, first word, domain-like
        variants = [name]
        if ' ' in name:
            variants.append(name.split()[0])
        # Remove common suffixes
        for suffix in [' inc', ' inc.', ' corp', ' ltd', ' llc', ' co']:
            if name.endswith(suffix):
                variants.append(name[:-len(suffix)].strip())

        for v in variants:
            if len(v) < 3:
                continue
            if v in sender_lower or v in subject_lower:
                return company

    return None


def load_responses():
    """Load existing responses from file."""
    if RESPONSES_FILE.exists():
        return json.loads(RESPONSES_FILE.read_text())
    return {'responses': [], 'last_scan': None}


def save_responses(data):
    """Save responses to file."""
    RESPONSES_FILE.write_text(json.dumps(data, indent=2))


def scan_emails(days_back=30, verbose=False):
    """Scan Gmail for job application responses."""
    service = get_gmail_service()
    companies = get_companies()

    if not companies:
        print('No companies found in outputs.md')
        return []

    if verbose:
        print(f'Scanning for emails from {len(companies)} companies...')

    after_date = (datetime.now() - timedelta(days=days_back)).strftime('%Y/%m/%d')
    query = build_company_query(companies, after_date)

    if verbose:
        print(f'Query: {query[:200]}...' if len(query) > 200 else f'Query: {query}')

    # Fetch messages
    all_messages = []
    page_token = None
    while True:
        kwargs = {'userId': 'me', 'q': query, 'maxResults': 100}
        if page_token:
            kwargs['pageToken'] = page_token
        result = service.users().messages().list(**kwargs).execute()
        messages = result.get('messages', [])
        all_messages.extend(messages)
        page_token = result.get('nextPageToken')
        if not page_token or len(all_messages) >= 500:
            break

    if verbose:
        print(f'Found {len(all_messages)} candidate emails')

    # Load existing to deduplicate
    existing = load_responses()
    seen_ids = {r['email_id'] for r in existing['responses']}

    new_responses = []
    for msg_ref in all_messages:
        msg_id = msg_ref['id']
        if msg_id in seen_ids:
            continue

        msg = service.users().messages().get(
            userId='me', id=msg_id, format='full'
        ).execute()

        headers = msg.get('payload', {}).get('headers', [])
        sender = get_header(headers, 'From')
        subject = get_header(headers, 'Subject')
        date_str = get_header(headers, 'Date')

        company = match_company(sender, subject, companies)
        if not company:
            continue

        body = extract_body(msg.get('payload', {}))
        category = classify_email(subject, body)
        deadline = extract_deadline(body) if category in ('assessment', 'form') else None

        # Parse date
        try:
            email_date = parsedate_to_datetime(date_str).strftime('%Y-%m-%d %H:%M')
        except Exception:
            email_date = datetime.now().strftime('%Y-%m-%d %H:%M')

        response = {
            'email_id': msg_id,
            'company': company,
            'subject': subject[:200],
            'sender': sender[:200],
            'date': email_date,
            'category': category,
            'deadline': deadline,
            'checked': False,
            'snippet': msg.get('snippet', '')[:300],
        }

        new_responses.append(response)
        if verbose:
            print(f'  [{category.upper()}] {company}: {subject[:60]}')

    # Merge with existing
    existing['responses'].extend(new_responses)
    existing['responses'].sort(key=lambda r: r['date'], reverse=True)
    existing['last_scan'] = datetime.now().strftime('%Y-%m-%d %H:%M')
    save_responses(existing)

    if verbose:
        print(f'\nAdded {len(new_responses)} new responses ({len(existing["responses"])} total)')

    return new_responses


def main():
    parser = argparse.ArgumentParser(description='Scan Gmail for job application responses')
    parser.add_argument('--auth', action='store_true', help='Run OAuth flow (first-time setup)')
    parser.add_argument('--days', type=int, default=30, help='How many days back to scan')
    parser.add_argument('--verbose', '-v', action='store_true', help='Print progress')
    args = parser.parse_args()

    if args.auth:
        print('Starting OAuth flow...')
        get_gmail_service()
        print(f'Authenticated. Token saved to {TOKEN_FILE}')
        return

    results = scan_emails(days_back=args.days, verbose=args.verbose)
    if not results:
        print('No new responses found.')


if __name__ == '__main__':
    main()
