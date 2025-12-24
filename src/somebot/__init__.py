
# somebot/__init__.py
from pathlib import Path

import dotenv

dotenv.load_dotenv()
project_root = Path(__file__).parent.parent.parent
