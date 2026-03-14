import os
import sys
from pathlib import Path
from athena.sessions import create_session, append_checkpoint
from athena.core.config import SESSIONS_DIR

# Fix Windows Unicode encoding
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def demo_athena_library():
    print("--- Athena Library Integration Demo ---")
    
    # 1. Create a session using the library
    print("Creating a new persistent session...")
    session_path = create_session()
    print(f"Session created at: {session_path}")
    
    # 2. Inject a "fact" using the library's checkpoint system
    print("Injecting fact into session log...")
    append_checkpoint(
        summary="User Profile Update",
        bullets=[
            "Athena's favorite color is Cosmic Violet (verified via library).",
            "Athena's primary developer is Antigravity."
        ],
        log_path=session_path
    )
    print("Fact appended to session log.")
    
    # 3. Verify the file exists and has the content
    content = session_path.read_text(encoding='utf-8')
    print("\n--- Current Session Log Content (Sample) ---")
    # Only print first few lines to avoid flooding terminal
    print(content[:500] + "...")
    print("------------------------------------\n")
    
    print("The Athena library is now managing the persistent memory layer.")

if __name__ == "__main__":
    demo_athena_library()
