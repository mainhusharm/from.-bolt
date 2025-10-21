import os
import subprocess
import signal
import sys
import time

processes = []


def signal_handler(sig, frame):
    print('Stopping servers...')
    for p in processes:
        try:
            os.killpg(os.getpgid(p.pid), signal.SIGTERM)
        except Exception:
            pass
    sys.exit(0)


signal.signal(signal.SIGINT, signal_handler)


def run(cmd, cwd=None):
    return subprocess.run(cmd, check=True, cwd=cwd)


def ensure_node_deps():
    print('Installing Node.js dependencies...')
    try:
        run(['npm', 'install'])
        # Install sub-service deps
        for svc_dir in ['customer-service', 'trade_mentor_service', 'signal_generator', 'lot_size_calculator']:
            if os.path.isdir(svc_dir):
                print(f'Installing deps in {svc_dir}...')
                run(['npm', 'install'], cwd=svc_dir)
        print('Node.js dependencies installed successfully.')
    except subprocess.CalledProcessError as e:
        print(f'Error installing Node.js dependencies: {e}')
        sys.exit(1)


def build_frontend():
    print('Building frontend...')
    try:
        run(['npm', 'run', 'build'])
        print('Frontend built successfully.')
    except subprocess.CalledProcessError as e:
        print(f'Error building frontend: {e}')
        sys.exit(1)


def install_python_deps():
    print('Installing Python dependencies...')
    try:
        # Journal service
        if os.path.exists('journal/requirements.txt'):
            run(['pip3', 'install', '-r', 'journal/requirements.txt'])
        # Forex data service
        if os.path.exists('forex_data_service/requirements.txt'):
            run(['pip3', 'install', '-r', 'forex_data_service/requirements.txt'])
        print('Python dependencies installed successfully.')
    except subprocess.CalledProcessError as e:
        print(f'Error installing Python dependencies: {e}')
        sys.exit(1)


def kill_process_on_port(port):
    try:
        result = subprocess.run(['lsof', '-ti', f':{port}'], capture_output=True, text=True)
        pids = result.stdout.strip().split('\n')
        for pid in pids:
            if pid:
                print(f'Killing process {pid} on port {port}')
                os.kill(int(pid), signal.SIGKILL)
    except Exception as e:
        print(f'Error killing process on port {port}: {e}')


def setup_database():
    db_dir = os.path.join('instance')
    os.makedirs(db_dir, exist_ok=True)
    db_file = os.path.join(db_dir, 'dev.db')
    if os.path.exists(db_file):
        print('Removing old database file...')
        os.remove(db_file)
    print('Creating new database...')
    try:
        run(['python3', 'create_db.py'])
        print('Database created successfully.')
    except subprocess.CalledProcessError as e:
        print(f'Error creating database: {e}')
        sys.exit(1)


# Kill existing services before setting up the environment
for port in [5000, 5005, 5007, 5008, 5009, 5175, 3002, 3005]:
    kill_process_on_port(port)

# Install deps and build
ensure_node_deps()
install_python_deps()
build_frontend()
setup_database()

services = [
    {
        'name': 'journal_service',
        'command': 'PYTHONPATH=. python3 journal/run_journal.py',
        'cwd': '.',
        'port': 5000,
    },
    {
        'name': 'forex_data_service',
        'command': 'python3 forex_data_service/server.py',
        'cwd': '.',
        'port': 5009,
    },
    {
        'name': 'lot_size_calculator',
        'command': 'node lot_size_calculator/server.js',
        'cwd': '.',
        'port': 3002,
    },
    {
        'name': 'signal_generator',
        'command': 'node signal_generator/index.js',
        'cwd': '.',
        'port': 5005,
    },
    {
        'name': 'customer_service',
        'command': 'node customer-service/server.js',
        'cwd': '.',
        'port': 5007,
    },
    {
        'name': 'trade_mentor_service',
        'command': 'node trade_mentor_service/server.js',
        'cwd': '.',
        'port': 5008,
    },
    {
        'name': 'frontend',
        'command': 'npm run dev',
        'cwd': '.',
        'port': 5175,
    },
]

for service in services:
    try:
        print(f"Starting {service['name']} service...")
        pro = subprocess.Popen(
            service['command'],
            shell=True,
            preexec_fn=os.setsid,
            cwd=service['cwd'],
            stderr=subprocess.STDOUT,
        )
        processes.append(pro)
    except Exception as e:
        print(f"Error starting {service['name']} service: {e}")

print('All services started.')

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    signal_handler(None, None)
