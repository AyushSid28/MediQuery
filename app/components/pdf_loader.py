import os
from langchain_community.document_loaders import DirectoryLoader,PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from app.common.logger import get_loader
from app.common.custom_exception import CustomException

from app.config.settings import DATA_PATH,CHUNK_SIZE,CHUNK_OVERLAP


logger=get_logger(__name__)

def load_pdf_files():
    try:
        if not os.path.exists(DATA_PATH):
            raise CustomException("Data path doesnt exist")

        logger.info(f"Loading PDF Files from {DATA_PATH}",loader_cls=PyPDFLoader)
        loader=DirectoryLoader(DATA_PATH,"*.pdf")
        documents=loader.load()

        if not documents:
             logger.warning("No pdf were found")

        else:
            logger.info(f"Successfully Fetched {len(documents)} documents")


        return documents

    except Exception as e:
        error_message=CustomException("Failed to load PDF",e)
        logger.error(str(error_message))
        return[]

def create_text_chunks(documents):
    try:
        if not documents:
            raise CustomException("No documents were found")
        
        logger.info(f"Splitting {len(documents)} documents into chunks")

        text_splitter=RecursiveCharacterTextSplitter(chunk_size=CHUNK_SIZE,chunk_overlap=CHUNK_OVERLAP)

        text_chunks=text_splitter.split_documents(documents)

        logger.info(f"Generated {len(text_chunks)} text chunks")

        return text_chunks
        
    except Exception as e:
        error_message=CustomException("Failed to generate chunks",e)
        logger.error(str(error_message))
        return []


