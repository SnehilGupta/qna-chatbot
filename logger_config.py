import logging
import os
from datetime import datetime

def setup_logger(name: str, level: str = "INFO") -> logging.Logger:
    """
    Set up a logger with both file and console handlers.
    
    Args:
        name: Logger name (usually __name__)
        level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
    
    Returns:
        Configured logger instance
    """
    
    # Create logs directory if it doesn't exist
    logs_dir = "logs"
    if not os.path.exists(logs_dir):
        os.makedirs(logs_dir)
    
    # Create logger
    logger = logging.getLogger(name)
    
    # Prevent duplicate handlers if logger already exists
    if logger.handlers:
        return logger
    
    # Set level
    numeric_level = getattr(logging, level.upper(), logging.INFO)
    logger.setLevel(numeric_level)
    
    # Create formatters
    detailed_formatter = logging.Formatter(
        '%(asctime)s | %(name)s | %(levelname)s | %(funcName)s:%(lineno)d | %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    simple_formatter = logging.Formatter(
        '%(asctime)s | %(levelname)s | %(message)s',
        datefmt='%H:%M:%S'
    )
    
    # File handler for detailed logs
    log_filename = f"{logs_dir}/chatbot_{datetime.now().strftime('%Y%m%d')}.log"
    file_handler = logging.FileHandler(log_filename)
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(detailed_formatter)
    
    # Console handler for user-friendly logs
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(simple_formatter)
    
    # Add handlers to logger
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    return logger

def log_function_entry(logger: logging.Logger, func_name: str, **kwargs):
    """Log function entry with parameters."""
    params = ", ".join([f"{k}={v}" for k, v in kwargs.items() if not k.startswith('_')])
    logger.debug(f"🔵 ENTERING {func_name}({params})")

def log_function_exit(logger: logging.Logger, func_name: str, result=None):
    """Log function exit with result."""
    if result is not None:
        logger.debug(f"🟢 EXITING {func_name} -> {type(result).__name__}")
    else:
        logger.debug(f"🟢 EXITING {func_name}")

def log_error(logger: logging.Logger, func_name: str, error: Exception):
    """Log error with context."""
    logger.error(f"🔴 ERROR in {func_name}: {type(error).__name__}: {str(error)}")

def log_user_action(logger: logging.Logger, action: str, details: str = ""):
    """Log user actions for debugging."""
    logger.info(f"👤 USER ACTION: {action} {details}")

def log_system_event(logger: logging.Logger, event: str, details: str = ""):
    """Log system events."""
    logger.info(f"⚙️ SYSTEM: {event} {details}")

def log_database_operation(logger: logging.Logger, operation: str, table: str, details: str = ""):
    """Log database operations."""
    logger.info(f"💾 DATABASE: {operation} on {table} {details}")

def log_api_call(logger: logging.Logger, api: str, status: str, details: str = ""):
    """Log API calls."""
    logger.info(f"🌐 API CALL: {api} - {status} {details}")