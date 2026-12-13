#!/usr/bin/env python3
"""Local dashboard server for the job application tracker."""

import csv
import io
import json
import re
import subprocess
import webbrowser
from datetime import datetime, timedelta
from http.server import HTTPServer, BaseHTTPRequestHandler
from pathlib import Path
from threading import Timer

PORT = 8742
BASE_DIR = Path(__file__).parent

MY_SKILLS = [
    'Python', 'C++', 'C#', 'Java', 'JavaScript', 'TypeScript', 'SQL', 'R',
    'PyTorch', 'TensorFlow', 'Scikit-Learn', 'Deep Learning', 'Computer Vision',
    'NLP', 'Image Segmentation', 'OpenCV', 'CNN', 'U-Net',
    'ROS', 'Docker', 'Linux', 'Git', 'AWS',
    'Azure', 'Cloud', 'Django', 'Flask', 'React', 'Next.js', 'REST APIs',
    'Pandas', 'NumPy', 'Matplotlib', 'Power BI', 'MongoDB', 'MySQL', 'Firebase',
    'Software Engineering', 'Full-Stack', 'Data Science', 'AI', 'LLMs',
    'RAG', 'YOLO', 'Hugging Face', 'LangChain',
]

SKILL_ADVICE = {
    'Distributed Systems': 'Read DDIA and build a small replicated service (queue or key-value store).',
    'Robotics': 'Frame a project end to end as a robot system (sense, plan, act), even in simulation.',
    'Perception': 'Package your vision work as a perception pipeline: detections in, tracked objects out, with latency numbers.',
    'Autonomy': 'Build a small autonomy stack in simulation: localization, planning and a behavior layer.',
    'Simulation': 'Spin up a Gazebo or Isaac Sim scene and run your code against it.',
    'Motion Planning': 'Implement RRT* or A* on a 2D map, then try MoveIt on a simulated arm.',
    'Reinforcement Learning': 'Train a PPO agent on a Gym or MuJoCo task and write up what you tuned.',
    'SLAM': 'Run ORB-SLAM or LIO-SAM on a public dataset and write up the results.',
    'Sensor Fusion': 'Build a Kalman filter demo that fuses IMU and GPS or LiDAR data.',
    'Navigation': 'Get Nav2 running in simulation and tune a planner and costmap.',
    'LiDAR': 'Work through point-cloud basics (filtering, ground removal, clustering) with Open3D on KITTI.',
    'Point Clouds': 'Try Open3D or PCL: registration (ICP) and clustering on a public scan dataset.',
    '3D Mapping': 'Build a small map from a public dataset with an off-the-shelf mapper.',
    'Calibration': 'Do a camera intrinsics and extrinsics calibration with OpenCV and report reprojection error.',
    'CUDA': 'Write a custom CUDA kernel for a simple matrix op and benchmark it against PyTorch.',
    'Model Optimization': 'Quantize and prune one of your CNNs, then compare latency and accuracy.',
    'Model Serving': 'Serve a model behind a FastAPI or Triton endpoint and load-test it.',
    'ML Systems': 'Build a small training and serving pipeline with experiment tracking.',
    'API Design': 'Design and document a REST or gRPC API with versioning and pagination.',
    'Databases': 'Go deeper on indexing, transactions and query plans.',
    'Embedded Systems': 'Do a small microcontroller project: interrupts, a sensor over I2C/SPI.',
    'Edge Computing': 'Deploy a model to a Jetson or Raspberry Pi and measure latency.',
    'Agents': 'Build a tool-using LLM agent with evals and failure handling.',
    'Cloud Infrastructure': 'Deploy a small service with Terraform and CI/CD on AWS.',
    'Systems Programming': 'Write a small multithreaded server or memory allocator in C++ and profile it.',
    'Customer-Facing': 'Your Klipit and GelSight experience covers this — highlight stakeholder demos.',
    'Blockchain': 'A small smart contract or web3 integration project would cover this niche.',
    'Research': 'Your published conference paper and hackathon R&D work count here.',
    'Welding Robotics': 'Domain-specific — frame your robot and vision work as transferable.',
    'Data Pipelines': 'Your Azure RPA and Power BI work is relevant; frame as ETL pipelines.',
    'GraphQL': 'Build a small GraphQL API alongside your existing REST experience.',
    'Node.js': 'Your Next.js and React experience covers the Node runtime.',
    'Ruby': 'Stripe-specific; your Python and software engineering skills transfer directly.',
    'Whole-Body Control': 'Domain-specific — your robotics background applies.',
}

SKILL_PATTERNS = [
    (r'robot|ros\b', ['Python', 'C++', 'ROS', 'Robotics']),
    (r'autonomy|autonomous', ['Python', 'C++', 'Robotics', 'Autonomy']),
    (r'perception', ['Computer Vision', 'Deep Learning', 'Python', 'C++', 'Perception']),
    (r'slam', ['C++', 'SLAM', 'ROS', 'LiDAR']),
    (r'motion\s*plan', ['C++', 'Python', 'Motion Planning', 'ROS', 'Robotics']),
    (r'lidar', ['C++', 'LiDAR', 'Point Clouds', 'ROS']),
    (r'calibrat', ['C++', 'Python', 'Calibration', 'SLAM', 'Sensor Fusion']),
    (r'navigation', ['Python', 'ROS', 'Robotics', 'SLAM', 'Navigation']),
    (r'humanoid', ['Python', 'PyTorch', 'Reinforcement Learning', 'Robotics', 'Whole-Body Control']),
    (r'sensor\s*fusion', ['C++', 'Python', 'Sensor Fusion']),
    (r'ml\s*engineer|machine\s*learning', ['Python', 'Deep Learning', 'PyTorch', 'ML Systems']),
    (r'deep\s*learning', ['Python', 'Deep Learning', 'PyTorch', 'C++']),
    (r'computer\s*vision|\bcv\b', ['Python', 'Computer Vision', 'Deep Learning']),
    (r'\bnlp\b|natural\s*language', ['Python', 'NLP', 'Deep Learning']),
    (r'ai\s*engineer|applied\s*ai', ['Python', 'AI', 'Deep Learning', 'Software Engineering']),
    (r'ai\s*research|research\s*scientist', ['Python', 'Deep Learning', 'Research', 'PyTorch', 'NLP']),
    (r'model\s*optim', ['Python', 'PyTorch', 'Model Optimization', 'C++', 'CUDA']),
    (r'model\s*serv', ['Python', 'Deep Learning', 'Model Serving', 'CUDA']),
    (r'data\s*scien', ['Python', 'Data Science', 'Deep Learning', 'SQL']),
    (r'\bagent', ['Python', 'LLMs', 'Agents', 'Software Engineering', 'AI']),
    (r'reinforcement', ['Python', 'PyTorch', 'Reinforcement Learning']),
    (r'forward\s*deployed|\bfde\b', ['Python', 'SQL', 'Software Engineering', 'Customer-Facing']),
    (r'full.?stack', ['TypeScript', 'React', 'Software Engineering', 'Full-Stack']),
    (r'backend', ['Python', 'Software Engineering', 'API Design', 'Cloud']),
    (r'systems?\s*eng|systems?\s*prog', ['C++', 'Systems Programming', 'Software Engineering', 'Linux']),
    (r'kernel', ['C++', 'Systems Programming', 'CUDA', 'Linux']),
    (r'edge\s*comput', ['C++', 'Linux', 'Edge Computing', 'Embedded Systems']),
    (r'embedded', ['C++', 'Linux', 'Embedded Systems']),
    (r'infrastructure|platform', ['Python', 'Cloud', 'Software Engineering', 'Linux']),
    (r'database|(?<!\w)engine(?!\w)', ['C++', 'Databases', 'SQL', 'Systems Programming']),
    (r'software\s*eng|\bswe\b|\bsde\b', ['Python', 'Software Engineering']),
]


def parse_outputs_md():
    path = BASE_DIR / 'outputs.md'
    if not path.exists():
        return []
    rows = []
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line.startswith('|'):
            continue
        cells = [c.strip() for c in line.split('|')[1:-1]]
        if len(cells) < 4:
            continue
        date_str = cells[0].strip()
        if not re.match(r'\d{4}-\d{2}-\d{2}', date_str):
            continue
        company = cells[1].strip()
        role = cells[2].strip()
        link = cells[3].strip()
        if link in ('—', '— (completed manually)', ''):
            link = ''
        rows.append({
            'date': date_str,
            'company': company,
            'role': role,
            'link': link,
        })
    return rows


def parse_unfinished_csv():
    path = BASE_DIR / 'unfinished.csv'
    if not path.exists():
        return []
    rows = []
    text = path.read_text()
    reader = csv.DictReader(io.StringIO(text))
    for row in reader:
        link = (row.get('Link') or '').strip()
        company = (row.get('Company') or '').strip()
        role = (row.get('Role') or '').strip()
        reason = (row.get('Reason') or '').strip()
        if not company:
            continue
        # Unquoted commas in the free-text reason spill into extra columns; stitch them back
        extra = row.get(None)
        if extra:
            reason = ', '.join([reason] + [c.strip() for c in extra])
        short_reason, actionable = bucket_reason(reason)
        rows.append({
            'company': company,
            'role': role,
            'reason': short_reason,
            'detail': reason,
            'actionable': actionable,
            'link': link,
        })
    return rows


# (bucket, actionable, pattern) — first match wins, so order matters
# e.g. "posting closed (Workday 404)" must hit Posting closed before Login / account
REASON_BUCKETS = [
    ('On hold', True, r'on hold'),
    ('Already applied', False, r'already applied'),
    ('Posting closed', False, r'closed|expired|no longer|not found|taken down|not open|\b40[14]\b|\b410\b|unposted'),
    ('No matching role', False, r'no new.grad|no .*posting found'),
    ('Ineligible', False, r'ineligible|sponsorship|work authorization|export control|clearance|graduat|not a fit|not clearly|requires (?:current )?(?:phd|ee)'),
    ('CAPTCHA', True, r'captcha'),
    ('Needs your submit', True, r'filled|attestation|one-click|click submit|signature|tick'),
    ('Login / account', True, r'login|account|portal|password|sign.?in'),
    ('Re-fill needed', True, r're-?fill|full fill|transcript|upload'),
]


def bucket_reason(reason):
    for label, actionable, pattern in REASON_BUCKETS:
        if re.search(pattern, reason, re.IGNORECASE):
            return label, actionable
    return 'Other', True


def assign_skills(role_title):
    collected = []
    seen = set()
    for pattern, skills in SKILL_PATTERNS:
        if re.search(pattern, role_title, re.IGNORECASE):
            for s in skills:
                if s not in seen:
                    seen.add(s)
                    collected.append(s)
    if not collected:
        collected = ['Python', 'Software Engineering']
    return collected[:5]


def classify(role, skills):
    if re.search(r'robot|autonomy|perception|slam|lidar|motion|humanoid|calibrat|navigation', role, re.IGNORECASE):
        return 'Robotics'
    if any(s in skills for s in ('Robotics', 'ROS', 'SLAM', 'Autonomy')):
        return 'Robotics'
    if re.search(
        r'\b(?:ml|ai|cv|machine\s*learning|computer\s*vision|data\s*scien|model\s*optim|deep\s*learning)\b|researcher',
        role, re.IGNORECASE,
    ):
        return 'ML / AI'
    if any(s in skills for s in ('Deep Learning', 'Model Serving', 'Model Optimization')):
        return 'ML / AI'
    if re.search(r'agent', role, re.IGNORECASE) and any(s in skills for s in ('Agents', 'LLMs')):
        return 'ML / AI'
    return 'SWE'


def estimate_posted(apply_date_str):
    try:
        d = datetime.strptime(apply_date_str, '%Y-%m-%d')
        posted = d - timedelta(days=7)
        return posted.strftime('%Y-%m-%d')
    except ValueError:
        return apply_date_str


def get_dashboard_data():
    raw_submitted = parse_outputs_md()
    raw_unfinished = parse_unfinished_csv()

    submitted = []
    for row in raw_submitted:
        skills = assign_skills(row['role'])
        cat = classify(row['role'], skills)
        submitted.append({
            'date': row['date'],
            'company': row['company'],
            'role': row['role'],
            'link': row['link'],
            'skills': skills,
            'posted': estimate_posted(row['date']),
            'cat': cat,
        })

    unfinished = []
    for row in raw_unfinished:
        skills = assign_skills(row['role'])
        cat = classify(row['role'], skills)
        unfinished.append({
            'company': row['company'],
            'role': row['role'],
            'reason': row['reason'],
            'detail': row['detail'],
            'actionable': row['actionable'],
            'link': row['link'],
            'cat': cat,
        })

    updated = datetime.now().strftime('%Y-%m-%d')

    return {
        'submitted': submitted,
        'unfinished': unfinished,
        'mySkills': MY_SKILLS,
        'skillAdvice': SKILL_ADVICE,
        'updated': updated,
    }


def get_suggestions(body):
    view = body.get('view', 'overview')
    gaps = body.get('gaps', [])
    n_submitted = body.get('totalApps', 0)
    fit = body.get('fitScore', 0)
    gap_names = ', '.join(str(g) for g in gaps[:6]) if gaps else 'none identified'

    prompt = (
        "You are a career advisor for Megha Manoj, an MS AI student at Northeastern "
        "(May 2027 grad, F-1 visa, needs STEM OPT then H-1B sponsorship). "
        f"She has submitted {n_submitted} job applications. "
        f"Current view: {view}. Overall fit score: {fit}%. "
        f"Her top skill gaps (skills employers ask for that she lacks): {gap_names}.\n\n"
        "Give 3-4 specific, actionable improvement suggestions for her job search strategy, "
        "skills development, and application approach. Be concrete — name technologies, "
        "projects, or tactics she should try.\n\n"
        "Format your response as a JSON array of objects, each with:\n"
        '- "label": short title (5 words max)\n'
        '- "text": 2-3 sentences of advice\n\n'
        "Return ONLY the JSON array, no other text."
    )

    try:
        result = subprocess.run(
            [
                'claude', '-p', prompt,
                '--output-format', 'text',
                '--model', 'sonnet',
                '--max-turns', '1',
                '--allowedTools', '',
            ],
            capture_output=True,
            text=True,
            timeout=120,
        )
        if result.returncode != 0:
            return {'suggestions': [], 'source': 'fallback', 'error': result.stderr.strip()}

        raw = result.stdout.strip()
        # Extract JSON array from the response
        match = re.search(r'\[.*\]', raw, re.DOTALL)
        if match:
            suggestions = json.loads(match.group())
            return {'suggestions': suggestions, 'source': 'claude'}
        return {'suggestions': [], 'source': 'fallback', 'error': 'Could not parse Claude response'}
    except subprocess.TimeoutExpired:
        return {'suggestions': [], 'source': 'fallback', 'error': 'Claude request timed out'}
    except FileNotFoundError:
        return {'suggestions': [], 'source': 'fallback', 'error': 'claude CLI not found'}
    except Exception as e:
        return {'suggestions': [], 'source': 'fallback', 'error': str(e)}


def complete_unfinished(body):
    link = body.get('link', '').strip()
    company = body.get('company', '').strip()
    if not link and not company:
        return {'ok': False, 'error': 'Provide "link" or "company" to identify the entry.'}

    csv_path = BASE_DIR / 'unfinished.csv'
    if not csv_path.exists():
        return {'ok': False, 'error': 'unfinished.csv not found.'}

    text = csv_path.read_text()
    reader = csv.DictReader(io.StringIO(text))
    remaining = []
    matched = None
    for row in reader:
        row_link = row.get('Link', '').strip()
        row_company = row.get('Company', '').strip()
        is_match = (link and link in row_link) or (not link and company.lower() in row_company.lower())
        if is_match and matched is None:
            matched = row
        else:
            remaining.append(row)

    if not matched:
        return {'ok': False, 'error': 'No matching entry found in unfinished.csv.'}

    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=['Link', 'Company', 'Role', 'Reason'])
    writer.writeheader()
    writer.writerows(remaining)
    csv_path.write_text(buf.getvalue())

    today = datetime.now().strftime('%Y-%m-%d')
    m_company = matched.get('Company', '').strip()
    m_role = matched.get('Role', '').strip()
    m_link = matched.get('Link', '').strip()
    new_line = f'| {today} | {m_company} | {m_role} | {m_link} |'

    outputs_path = BASE_DIR / 'outputs.md'
    content = outputs_path.read_text() if outputs_path.exists() else ''
    if not content.endswith('\n'):
        content += '\n'
    content += new_line + '\n'
    outputs_path.write_text(content)

    return {'ok': True, 'moved': {'company': m_company, 'role': m_role, 'date': today}}


RESPONSES_FILE = BASE_DIR / 'responses.json'


def get_responses():
    if RESPONSES_FILE.exists():
        return json.loads(RESPONSES_FILE.read_text())
    return {'responses': [], 'last_scan': None}


def update_response(body):
    email_id = body.get('email_id', '').strip()
    if not email_id:
        return {'ok': False, 'error': 'Missing email_id'}

    data = get_responses()
    for r in data['responses']:
        if r['email_id'] == email_id:
            if 'checked' in body:
                r['checked'] = bool(body['checked'])
            if 'category' in body:
                r['category'] = body['category']
            if 'notes' in body:
                r['notes'] = body['notes']
            RESPONSES_FILE.write_text(json.dumps(data, indent=2))
            return {'ok': True, 'response': r}

    return {'ok': False, 'error': 'Response not found'}


def trigger_scan(body):
    days = body.get('days', 30)
    try:
        from gmail_scanner import scan_emails
        new = scan_emails(days_back=days, verbose=False)
        return {'ok': True, 'new_count': len(new)}
    except SystemExit as e:
        return {'ok': False, 'error': str(e)}
    except Exception as e:
        return {'ok': False, 'error': str(e)}


def add_manual_response(body):
    company = body.get('company', '').strip()
    category = body.get('category', 'info').strip()
    notes = body.get('notes', '').strip()
    deadline = body.get('deadline', '').strip() or None

    if not company:
        return {'ok': False, 'error': 'Missing company'}

    data = get_responses()
    response = {
        'email_id': f'manual-{datetime.now().strftime("%Y%m%d%H%M%S")}-{len(data["responses"])}',
        'company': company,
        'subject': notes or f'Manual entry: {category}',
        'sender': 'manual',
        'date': datetime.now().strftime('%Y-%m-%d %H:%M'),
        'category': category,
        'deadline': deadline,
        'checked': False,
        'snippet': notes,
    }
    data['responses'].insert(0, response)
    RESPONSES_FILE.write_text(json.dumps(data, indent=2))
    return {'ok': True, 'response': response}


def reclassify_responses():
    """Re-classify all responses using the updated classifier."""
    from gmail_scanner import classify_email
    data = get_responses()
    changed = 0
    for r in data['responses']:
        old_cat = r['category']
        new_cat = classify_email(r.get('subject', ''), r.get('snippet', ''))
        if new_cat != old_cat:
            r['category'] = new_cat
            changed += 1
    RESPONSES_FILE.write_text(json.dumps(data, indent=2))
    return {'ok': True, 'changed': changed, 'total': len(data['responses'])}


class Handler(BaseHTTPRequestHandler):
    def _cors_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')

    def _json_response(self, data, status=200):
        body = json.dumps(data).encode()
        self.send_response(status)
        self.send_header('Content-Type', 'application/json')
        self._cors_headers()
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self.send_response(204)
        self._cors_headers()
        self.end_headers()

    def do_GET(self):
        if self.path == '/' or self.path == '/index.html':
            fpath = BASE_DIR / 'dashboard.html'
            if not fpath.exists():
                self.send_error(404, 'dashboard.html not found')
                return
            content = fpath.read_bytes()
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Content-Length', str(len(content)))
            self.end_headers()
            self.wfile.write(content)

        elif self.path == '/api/data':
            data = get_dashboard_data()
            self._json_response(data)

        elif self.path == '/api/responses':
            data = get_responses()
            self._json_response(data)

        else:
            self.send_error(404)

    def do_POST(self):
        length = int(self.headers.get('Content-Length', 0))
        raw = self.rfile.read(length) if length else b'{}'
        try:
            body = json.loads(raw)
        except json.JSONDecodeError:
            body = {}

        if self.path == '/api/suggestions':
            result = get_suggestions(body)
            self._json_response(result)

        elif self.path == '/api/complete':
            result = complete_unfinished(body)
            self._json_response(result, status=200 if result.get('ok') else 400)

        elif self.path == '/api/responses/update':
            result = update_response(body)
            self._json_response(result, status=200 if result.get('ok') else 400)

        elif self.path == '/api/responses/scan':
            result = trigger_scan(body)
            self._json_response(result, status=200 if result.get('ok') else 400)

        elif self.path == '/api/responses/add':
            result = add_manual_response(body)
            self._json_response(result, status=200 if result.get('ok') else 400)

        elif self.path == '/api/responses/reclassify':
            result = reclassify_responses()
            self._json_response(result)

        else:
            self.send_error(404)

    def log_message(self, format, *args):
        pass  # silence per-request logs


def main():
    server = HTTPServer(('127.0.0.1', PORT), Handler)
    url = f'http://localhost:{PORT}'
    print(f'Dashboard running at {url}')
    print('Press Ctrl+C to stop.\n')
    Timer(0.5, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print('\nStopped.')
        server.server_close()


if __name__ == '__main__':
    main()
