import importlib.util
import sys
from pathlib import Path

root_dir = Path(__file__).resolve().parent
backend_dir = root_dir / "TCC-V9" / "TCC-V9" / "backend"

# Garante que a pasta backend venha antes na busca de módulos (ex.: `from app import create_app`)
if str(backend_dir) not in sys.path:
    sys.path.insert(0, str(backend_dir))

run_path = backend_dir / "run.py"
spec = importlib.util.spec_from_file_location("tcc_run", run_path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

app = module.app
