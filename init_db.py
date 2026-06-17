# # init_db.py
# import asyncio
# from core.db.database import engine, Base
# # Обязательно импортируем модели, чтобы SQLAlchemy «увидела» их перед созданием
# from models.discord_settings_model import BotSettingsModel
#
# async def init_models():
#     async with engine.begin() as conn:
#         print("Создаем таблицы в локальной SQLite...")
#         # delete_all если нужно очистить (осторожно)
#         # await conn.run_sync(Base.metadata.drop_all)
#         await conn.run_sync(Base.metadata.create_all)
#     print("Таблицы успешно созданы!")
#
# if __name__ == "__main__":
#     asyncio.run(init_models())