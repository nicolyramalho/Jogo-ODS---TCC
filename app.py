import importlib.util
from pathlib import Path

run_path = Path(__file__).resolve().parent / "TCC-V9" / "TCC-V9" / "backend" / "run.py"
spec = importlib.util.spec_from_file_location("tcc_run", run_path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

app = module.app
