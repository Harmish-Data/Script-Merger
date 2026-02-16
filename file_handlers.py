"""
File handlers for reading and processing different transcript formats.
Supports: TXT, SRT, VTT, DOCX, PDF
"""

import re
import logging
from pathlib import Path
from typing import Optional

try:
    from PyPDF2 import PdfReader
except ImportError:
    PdfReader = None

try:
    from docx import Document
except ImportError:
    Document = None


logger = logging.getLogger(__name__)


class TranscriptReader:
    """Handles reading and normalization of various transcript file formats."""
    
    @staticmethod
    def read_txt(file_path: Path) -> Optional[str]:
        """
        Read plain text file.
        
        Args:
            file_path: Path to .txt file
            
        Returns:
            File content as string, or None if error occurs
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            logger.info(f"Successfully read TXT file: {file_path.name}")
            return content.strip()
        except UnicodeDecodeError:
            # Try with different encoding
            try:
                with open(file_path, 'r', encoding='latin-1') as f:
                    content = f.read()
                logger.info(f"Successfully read TXT file with latin-1 encoding: {file_path.name}")
                return content.strip()
            except Exception as e:
                logger.error(f"Failed to read TXT file {file_path.name}: {e}")
                return None
        except Exception as e:
            logger.error(f"Failed to read TXT file {file_path.name}: {e}")
            return None
    
    @staticmethod
    def read_srt(file_path: Path) -> Optional[str]:
        """
        Read SRT subtitle file and remove timestamps and numbering.
        
        SRT format:
        1
        00:00:00,000 --> 00:00:02,000
        Subtitle text here
        
        Args:
            file_path: Path to .srt file
            
        Returns:
            Clean subtitle text without timestamps, or None if error occurs
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
        except UnicodeDecodeError:
            try:
                with open(file_path, 'r', encoding='latin-1') as f:
                    content = f.read()
            except Exception as e:
                logger.error(f"Failed to read SRT file {file_path.name}: {e}")
                return None
        except Exception as e:
            logger.error(f"Failed to read SRT file {file_path.name}: {e}")
            return None
        
        # Remove subtitle numbers (lines with only digits)
        # Remove timestamp lines (format: 00:00:00,000 --> 00:00:02,000)
        lines = content.split('\n')
        text_lines = []
        
        for line in lines:
            line = line.strip()
            # Skip empty lines
            if not line:
                continue
            # Skip subtitle numbers (purely numeric)
            if line.isdigit():
                continue
            # Skip timestamp lines
            if '-->' in line:
                continue
            # Keep actual subtitle text
            text_lines.append(line)
        
        result = '\n'.join(text_lines)
        logger.info(f"Successfully read and cleaned SRT file: {file_path.name}")
        return result.strip()
    
    @staticmethod
    def read_vtt(file_path: Path) -> Optional[str]:
        """
        Read VTT (WebVTT) subtitle file and remove timestamps and metadata.
        
        VTT format:
        WEBVTT
        
        00:00:00.000 --> 00:00:02.000
        Subtitle text here
        
        Args:
            file_path: Path to .vtt file
            
        Returns:
            Clean subtitle text without timestamps, or None if error occurs
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
        except UnicodeDecodeError:
            try:
                with open(file_path, 'r', encoding='latin-1') as f:
                    content = f.read()
            except Exception as e:
                logger.error(f"Failed to read VTT file {file_path.name}: {e}")
                return None
        except Exception as e:
            logger.error(f"Failed to read VTT file {file_path.name}: {e}")
            return None
        
        lines = content.split('\n')
        text_lines = []
        
        for line in lines:
            line = line.strip()
            # Skip empty lines
            if not line:
                continue
            # Skip WEBVTT header
            if line.startswith('WEBVTT') or line.startswith('NOTE'):
                continue
            # Skip timestamp lines (format: 00:00:00.000 --> 00:00:02.000)
            if '-->' in line:
                continue
            # Skip cue identifiers (optional lines before timestamps)
            if line.isdigit():
                continue
            # Keep actual subtitle text
            text_lines.append(line)
        
        result = '\n'.join(text_lines)
        logger.info(f"Successfully read and cleaned VTT file: {file_path.name}")
        return result.strip()
    
    @staticmethod
    def read_docx(file_path: Path) -> Optional[str]:
        """
        Read Microsoft Word DOCX file.
        
        Args:
            file_path: Path to .docx file
            
        Returns:
            Document text content, or None if error occurs
        """
        if Document is None:
            logger.error(f"python-docx library not installed. Cannot read {file_path.name}")
            return None
        
        try:
            doc = Document(file_path)
            # Extract text from all paragraphs
            paragraphs = [para.text for para in doc.paragraphs if para.text.strip()]
            content = '\n'.join(paragraphs)
            logger.info(f"Successfully read DOCX file: {file_path.name}")
            return content.strip()
        except Exception as e:
            logger.error(f"Failed to read DOCX file {file_path.name}: {e}")
            return None
    
    @staticmethod
    def read_pdf(file_path: Path) -> Optional[str]:
        """
        Read PDF file and extract text.
        
        Args:
            file_path: Path to .pdf file
            
        Returns:
            Extracted text content, or None if error occurs
        """
        if PdfReader is None:
            logger.error(f"PyPDF2 library not installed. Cannot read {file_path.name}")
            return None
        
        try:
            reader = PdfReader(file_path)
            text_parts = []
            
            # Extract text from all pages
            for page_num, page in enumerate(reader.pages, 1):
                try:
                    text = page.extract_text()
                    if text.strip():
                        text_parts.append(text.strip())
                except Exception as e:
                    logger.warning(f"Failed to extract text from page {page_num} of {file_path.name}: {e}")
            
            content = '\n'.join(text_parts)
            logger.info(f"Successfully read PDF file: {file_path.name} ({len(reader.pages)} pages)")
            return content.strip()
        except Exception as e:
            logger.error(f"Failed to read PDF file {file_path.name}: {e}")
            return None


def read_transcript_file(file_path: Path) -> Optional[str]:
    """
    Read and process a transcript file based on its extension.
    
    Args:
        file_path: Path to transcript file
        
    Returns:
        Processed text content, or None if file cannot be read
    """
    extension = file_path.suffix.lower()
    reader = TranscriptReader()
    
    handlers = {
        '.txt': reader.read_txt,
        '.srt': reader.read_srt,
        '.vtt': reader.read_vtt,
        '.docx': reader.read_docx,
        '.pdf': reader.read_pdf,
    }
    
    handler = handlers.get(extension)
    if handler is None:
        logger.warning(f"Unsupported file type: {file_path.name}")
        return None
    
    return handler(file_path)
