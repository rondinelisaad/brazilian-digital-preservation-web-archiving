import subprocess, sys
from pathlib import PurePosixPath
paths=subprocess.check_output(['git','ls-files','-z']).decode().split('\0')
blocked=[]
for name in filter(None,paths):
    parts=PurePosixPath(name).parts
    if name == 'audit/inventario_local.csv' or name.startswith(('data/private/','audit/private/','results/')) or any(x in ('.env','.venv','__pycache__') for x in parts) or name.lower().endswith(('.pdf','.docx','.zip','.tar.gz','.pre-cow','.bak')):
        blocked.append(name)
if blocked:
    print('Blocked tracked paths:', *blocked, sep='\n'); sys.exit(1)
print('PUBLIC_TREE_STATUS=PASSED')
