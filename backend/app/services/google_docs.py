# backend/app/services/google_docs.py
import os
import logging
from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

from app.core.config import settings

logger = logging.getLogger(__name__)

class GoogleDocsService:
    """
    Handles authentication and operations for the Google Docs API.
    """
    
    def __init__(self):
        self.scopes = ['https://www.googleapis.com/auth/documents']
        self.creds = None
        self.service = None
        self._initialize_service()

    def _initialize_service(self) -> None:
        """
        Loads the service account credentials and builds the API client.
        Fails gracefully if the JSON file is missing.
        """
        if settings.GOOGLE_APPLICATION_CREDENTIALS and os.path.exists(settings.GOOGLE_APPLICATION_CREDENTIALS):
            try:
                self.creds = service_account.Credentials.from_service_account_file(
                    settings.GOOGLE_APPLICATION_CREDENTIALS, scopes=self.scopes
                )
                self.service = build('docs', 'v1', credentials=self.creds)
                logger.info("Google Docs API service initialized successfully.")
            except Exception as e:
                logger.error(f"Failed to initialize Google Docs service: {e}", exc_info=True)
        else:
            logger.warning("Google credentials file not found. Google Docs integration is currently disabled.")

    def append_text(self, document_id: str, content: str) -> bool:
        """
        Appends formatted text to the end of a specified Google Document.
        """
        if not self.service:
            logger.error("Attempted to append text, but Google Docs service is not initialized.")
            return False

        try:
            requests = [
                {
                    'insertText': {
                        'endOfSegmentLocation': {
                            'segmentId': ''
                        },
                        'text': f"\n{content}\n"
                    }
                }
            ]
            
            self.service.documents().batchUpdate(
                documentId=document_id,
                body={'requests': requests}
            ).execute()
            
            logger.info(f"Successfully appended data to Google Doc ID: {document_id}")
            return True
            
        except HttpError as error:
            logger.error(f"An HTTP error occurred interacting with Google Docs API: {error}")
            return False