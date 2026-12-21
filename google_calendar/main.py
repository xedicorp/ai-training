from fastmcp import FastMCP
from google_calendar import create_event 
 
from datetime import datetime
from typing import Optional
import logging, sys, os, json, traceback

# Logging setup
script_dir = os.path.dirname(os.path.abspath(__file__))
log_file = os.path.join(script_dir, 'mcp_server.log')
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stderr),
        logging.FileHandler(log_file)
    ]
)
logger = logging.getLogger('google-integrator')

def print_stderr(*args, **kwargs):
    print(*args, file=sys.stderr, **kwargs)

def initialize_server():
    try:
        os.chdir(script_dir)
        credentials_path = os.path.join(script_dir, 'credentials.json')
        
        if not os.path.exists(credentials_path):
            raise FileNotFoundError(f"Missing credentials.json at {credentials_path}")
        with open(credentials_path) as f:
            json.load(f)  # Validate JSON

        mcp = FastMCP("google-integrator")

        # @mcp.tool()
        # def list_upcoming_calendar_events(max_results: int = 10) -> str:
        #     """List upcoming events from Google Calendar."""
        #     try:
        #         return list_upcoming_events(max_results)
        #     except Exception as e:
        #         logger.error("Error listing events", exc_info=True)
        #         return f"Error: {e}"

        @mcp.tool()
        def create_calendar_event(
            summary: str,
            start_time_str: str,
            end_time_str: str,
            description: Optional[str] = None,
            timezone: str = 'Asia/Kolkata'
        ) -> str:
            """Create a Google Calendar event."""
            try:
                return create_event(summary, start_time_str, end_time_str)
            except Exception as e:
                logger.error("Error creating event", exc_info=True)
                return f"Error: {e}" 
      

        return mcp

    except Exception as e:
        logger.error("Server initialization failed", exc_info=True)
        raise

if __name__ == '__main__':
    try:
        print_stderr(" Google Calendar & Gmail MCP Server")
        print_stderr(f" Logs saved to: {log_file}")
        print_stderr(" Initializing...")

        mcp = initialize_server()

        print_stderr("Server ready. Launching MCP...\n")
        mcp.run()
    except Exception as e:
        logger.error("Fatal error", exc_info=True)
        print_stderr(f" Startup failed: {e}")
        sys.exit(1)