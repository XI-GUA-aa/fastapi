"""
数据库连接配置
作用：创建数据库引擎和会话工厂，相当于整个系统的数据源
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.config import settings

#创建数据库引擎

engine = create_engine(
    settings.database_url,
    pool_pre_ping = True, ##先测试连通性，避免连接断开后报错
    pool_recycle = 3600,  ##每隔1小时回收一次连接
    echo = False,  ##不在控制台打印sql语句，调试的时候可以改为True
)
##创建会话工厂
#autoflush=False 不自动刷新 手动提交更安全
#autocommit=False 不自动提交 手动 更安全
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    ##数据库会话依赖
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
