import os
from typing import Optional

class Config:
    """Configuration class for the Telegram Bot API Middleware"""
    
    def __init__(self):
        # Telegram API credentials
        self.API_ID: int = 22568612
        self.API_HASH: str = "87c9e53f75237dfd5fd11b9bcfdabdc3"
        
        # Session string provided by user
        self.SESSION_STRING: str = os.getenv(
            "TELEGRAM_SESSION_STRING", 
            "BQFYXqQAT7fGiB6WpzwA-NQeSBk95OXU2i3inEIVz6hwER77NRyUfl7Putbtwfyt_z3NllQQT4LMng4OalEk5J0J01tcgUAtKsVm8hgwlX3PKy78f5upEVVQCoSazB_X_dz1RqsGbTnSIQLYyu7z3AlFaJQSw2bQEkMGV3xjKKLORkdjizst0Khm-xXTFzEwqsjOmpKmnYVyiX5wAGm0cToF-IXMNtfmarIrLCVhRihR2mo8zUw5B3xEZM2LTirkXOMBD5jXlrOPeWuhA_OKgsXVo8Jjn5ogz4dJOW0yM48sb6oKRz1Gysa7X41g0Rn1NyiUv_TxxxvngOpzf7i95q0OOZ2uYQAAAAHwhDH2AA"
        )
        
        # Bot username
        self.BOT_USERNAME: str = os.getenv("BOT_USERNAME", "@PYTHON_HARD_BOT")
        
        # API Configuration
        self.HOST: str = os.getenv("HOST", "0.0.0.0")
        self.PORT: int = int(os.getenv("PORT", "5000"))
        
        # Timeouts and limits
        self.REQUEST_TIMEOUT: int = int(os.getenv("REQUEST_TIMEOUT", "30"))
        self.MAX_RETRIES: int = int(os.getenv("MAX_RETRIES", "3"))
        
        # Validate required configuration
        self._validate_config()
    
    def _validate_config(self):
        """Validate that all required configuration is present"""
        if self.API_ID == 0:
            raise ValueError("TELEGRAM_API_ID environment variable is required")
        
        if not self.API_HASH:
            raise ValueError("TELEGRAM_API_HASH environment variable is required")
        
        if not self.SESSION_STRING:
            raise ValueError("TELEGRAM_SESSION_STRING is required")
        
        if not self.BOT_USERNAME:
            raise ValueError("BOT_USERNAME is required")

    def get_telegram_config(self) -> dict:
        """Get Telegram client configuration"""
        return {
            "api_id": self.API_ID,
            "api_hash": self.API_HASH,
            "session_string": self.SESSION_STRING
        }

    def get_api_config(self) -> dict:
        """Get API server configuration"""
        return {
            "host": self.HOST,
            "port": self.PORT,
            "timeout": self.REQUEST_TIMEOUT
        }
