import os

def get_safe_path(base_dir: str, requested_path: str) -> str:
    """
    Ensure the requested path is within the base directory.
    Prevents directory traversal attacks.
    """
    # Normalize paths
    abs_base = os.path.abspath(base_dir)
    abs_requested = os.path.abspath(os.path.join(base_dir, requested_path))
    
    # Check if the requested path starts with the base path
    if not abs_requested.startswith(abs_base):
        raise SecurityError(f"Access denied: {requested_path} is outside workspace.")
    
    return abs_requested

class SecurityError(Exception):
    pass
