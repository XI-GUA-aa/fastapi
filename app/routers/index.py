"""
首页路由
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.logger import logger
from app.db.session import get_db
from sqlalchemy import select
from app.models import User
from app.schemas.common import ajax_success

# 创建一个路由对象(一个路由对象就代表一个接口)
router = APIRouter()

@router.get("/", summary="后端首页")
def home():
    logger.info("有人访问了首页")
    # 接口要返回的内容
    return "你好呀, 恭喜你成功启动了后端~"

@router.get("/testDb")
def test_db(db: Session = Depends(get_db)):
    users = db.execute(select(User)).scalars().all()
    return ajax_success(data=[u.user_name for u in users])
