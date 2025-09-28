import sqlite3
import datetime
from typing import List, Dict, Optional
from logger_config import setup_logger, log_function_entry, log_function_exit, log_error, log_database_operation

class DatabaseManager:
    def __init__(self, db_path: str = "chatbot.db"):
        """Initialize database manager with SQLite database."""
        self.logger = setup_logger(__name__)
        self.db_path = db_path
        
        self.logger.info(f"🚀 Initializing DatabaseManager with database: {db_path}")
        log_function_entry(self.logger, "__init__", db_path=db_path)
        
        try:
            self.init_database()
            self.logger.info("✅ DatabaseManager initialized successfully")
        except Exception as e:
            log_error(self.logger, "__init__", e)
            raise
    
    def init_database(self):
        """Initialize database tables if they don't exist."""
        log_function_entry(self.logger, "init_database")
        self.logger.info("🔨 Starting database initialization...")
        
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                
                self.logger.info("📋 Creating sessions table if not exists...")
                log_database_operation(self.logger, "CREATE TABLE", "sessions")
                
                # Create sessions table
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS sessions (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        session_id TEXT UNIQUE NOT NULL,
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    )
                """)
                
                self.logger.info("💬 Creating messages table if not exists...")
                log_database_operation(self.logger, "CREATE TABLE", "messages")
                
                # Create messages table
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS messages (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        session_id TEXT NOT NULL,
                        role TEXT NOT NULL,
                        content TEXT NOT NULL,
                        timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        FOREIGN KEY (session_id) REFERENCES sessions (session_id)
                    )
                """)
                
                conn.commit()
                self.logger.info("✅ Database tables created/verified successfully")
                log_function_exit(self.logger, "init_database")
                
        except sqlite3.Error as e:
            log_error(self.logger, "init_database", e)
            self.logger.error(f"❌ Failed to initialize database: {e}")
            raise
    
    def create_session(self, session_id: str) -> bool:
        """Create a new chat session."""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT OR IGNORE INTO sessions (session_id) VALUES (?)",
                    (session_id,)
                )
                conn.commit()
                return True
        except sqlite3.Error as e:
            print(f"Error creating session: {e}")
            return False
    
    def add_message(self, session_id: str, role: str, content: str) -> bool:
        """Add a message to the chat history."""
        log_function_entry(self.logger, "add_message", session_id=session_id[:8], role=role, content_length=len(content))
        
        self.logger.info(f"💬 Adding {role} message to session {session_id[:8]}... (length: {len(content)} chars)")
        
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO messages (session_id, role, content) VALUES (?, ?, ?)",
                    (session_id, role, content)
                )
                conn.commit()
                
                log_database_operation(self.logger, "INSERT", "messages", f"role={role}")
                self.logger.info(f"✅ Message added successfully to session {session_id[:8]}...")
                log_function_exit(self.logger, "add_message", True)
                return True
                
        except sqlite3.Error as e:
            log_error(self.logger, "add_message", e)
            self.logger.error(f"❌ Failed to add message: {e}")
            return False
    
    def get_messages(self, session_id: str, limit: Optional[int] = None) -> List[Dict]:
        """Get messages for a specific session."""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                query = """
                    SELECT role, content, timestamp 
                    FROM messages 
                    WHERE session_id = ? 
                    ORDER BY timestamp ASC
                """
                if limit:
                    query += f" LIMIT {limit}"
                
                cursor.execute(query, (session_id,))
                rows = cursor.fetchall()
                
                return [
                    {
                        "role": row[0],
                        "content": row[1],
                        "timestamp": row[2]
                    }
                    for row in rows
                ]
        except sqlite3.Error as e:
            print(f"Error getting messages: {e}")
            return []
    
    def get_all_sessions(self) -> List[Dict]:
        """Get all chat sessions."""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    SELECT s.session_id, s.created_at, s.updated_at,
                           COUNT(m.id) as message_count
                    FROM sessions s
                    LEFT JOIN messages m ON s.session_id = m.session_id
                    GROUP BY s.session_id, s.created_at, s.updated_at
                    ORDER BY s.updated_at DESC
                """)
                rows = cursor.fetchall()
                
                return [
                    {
                        "session_id": row[0],
                        "created_at": row[1],
                        "updated_at": row[2],
                        "message_count": row[3]
                    }
                    for row in rows
                ]
        except sqlite3.Error as e:
            print(f"Error getting sessions: {e}")
            return []
    
    def delete_session(self, session_id: str) -> bool:
        """Delete a session and all its messages."""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                # Delete messages first
                cursor.execute("DELETE FROM messages WHERE session_id = ?", (session_id,))
                # Delete session
                cursor.execute("DELETE FROM sessions WHERE session_id = ?", (session_id,))
                conn.commit()
                return True
        except sqlite3.Error as e:
            print(f"Error deleting session: {e}")
            return False
    
    def clear_all_history(self) -> bool:
        """Clear all chat history."""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute("DELETE FROM messages")
                cursor.execute("DELETE FROM sessions")
                conn.commit()
                return True
        except sqlite3.Error as e:
            print(f"Error clearing history: {e}")
            return False
    
    def update_session_timestamp(self, session_id: str) -> bool:
        """Update session's last updated timestamp."""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute(
                    "UPDATE sessions SET updated_at = CURRENT_TIMESTAMP WHERE session_id = ?",
                    (session_id,)
                )
                conn.commit()
                return True
        except sqlite3.Error as e:
            print(f"Error updating session timestamp: {e}")
            return False