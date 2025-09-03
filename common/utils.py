from typing import Optional

def parse_bool(val: Optional[str]) -> Optional[bool]:
    if val is None: return None
    return val.lower() in ("1","true","yes","on")
