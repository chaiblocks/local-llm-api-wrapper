from fastapi import APIRouter
router = APIRouter()
@router.get('/models')
def list_models(): return ['llama3', 'mistral']
