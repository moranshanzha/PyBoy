from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routes import user, game, auth, resource, admin

app = FastAPI(title="游戏菜单界面系统", version="1.0.0")

# CORS配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(auth.router, prefix="/auth", tags=["认证"])
app.include_router(user.router, prefix="/user", tags=["用户管理"])
app.include_router(game.router, prefix="/game", tags=["游戏管理"])
app.include_router(resource.router, prefix="/resource", tags=["资源管理"])
app.include_router(admin.router, prefix="/admin", tags=["管理员管理"])

@app.get("/")
async def root():
    return {"message": "游戏菜单界面系统API"}
