import hashlib

# Local sandboxed user registry record layout matrix
USER_CREDENTIALS_REGISTRY = {
    "admin": hashlib.sha256("admin123".encode()).hexdigest(),
    "kaushali": hashlib.sha256("password123".encode()).hexdigest(),
    "student": hashlib.sha256("gitam2026".encode()).hexdigest()
}

def verify_user(username_input, password_input):
    """
    Validates user credentials against the secure local sandboxed database matrix.
    Returns True if authorized, False otherwise.
    """
    if not username_input or not password_input:
        return False
        
    sanitize_user = username_input.strip().lower()
    
    if sanitize_user in USER_CREDENTIALS_REGISTRY:
        # Secure Hash comparison pipeline
        hashed_input_password = hashlib.sha256(password_input.strip().encode()).hexdigest()
        if USER_CREDENTIALS_REGISTRY[sanitize_user] == hashed_input_password:
            return True
            
    return False