#!/usr/bin/env python3
"""
Script untuk membuat semua tabel di CockroachDB berdasarkan model SQLAlchemy
"""
import asyncio
import sys
import os

# Add the app directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'app'))

# Import all required modules at module level
from app.cores.config import settings
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.orm import declarative_base
# Import all models to ensure they are registered
from app.models import *
from app.db.database import Base

async def create_all_tables():
    """Membuat semua tabel berdasarkan model yang telah didefinisikan"""
    print("🚀 Memulai pembuatan tabel database...")

    try:

        print(f"🔗 Connecting to: {settings.DATABASE_URL[:50]}...")

        # Create engine dengan konfigurasi yang benar
        engine = create_async_engine(
            settings.DATABASE_URL,
            connect_args={
                "ssl": "require",
                "server_settings": {
                    "application_name": "rancang-ajar-create-tables",
                }
            }
        )

        async with engine.begin() as conn:
            print("📊 Membuat semua tabel...")
            await conn.run_sync(Base.metadata.create_all)
            print("✅ Semua tabel berhasil dibuat!")

            # Show created tables
            from sqlalchemy import text
            result = await conn.execute(text("SHOW TABLES;"))
            tables = result.fetchall()
            print(f"📋 Total {len(tables)} tabel yang dibuat:")
            for table in tables:
                print(f"   - {table[0]}")

        await engine.dispose()

    except Exception as e:
        print(f"❌ Error saat membuat tabel: {e}")
        import traceback
        traceback.print_exc()
        return False

    return True

async def drop_all_tables():
    """Menghapus semua tabel (HATI-HATI!)"""
    print("⚠️  WARNING: Akan menghapus SEMUA tabel!")
    confirm = input("Ketik 'YES' untuk konfirmasi: ")
    if confirm != 'YES':
        print("❌ Operasi dibatalkan")
        return False

    try:
        from app.cores.config import settings
        from sqlalchemy.ext.asyncio import create_async_engine
        from app.db.database import Base

        engine = create_async_engine(
            settings.DATABASE_URL,
            connect_args={
                "server_settings": {
                    "application_name": "rancang-ajar-drop-tables",
                }
            }
        )

        async with engine.begin() as conn:
            print("🗑️  Menghapus semua tabel...")
            await conn.run_sync(Base.metadata.drop_all)
            print("✅ Semua tabel berhasil dihapus!")

        await engine.dispose()
    except Exception as e:
        print(f"❌ Error saat menghapus tabel: {e}")
        return False

    return True

async def show_tables():
    """Menampilkan daftar tabel yang ada"""
    try:
        from app.cores.config import settings
        from sqlalchemy.ext.asyncio import create_async_engine

        engine = create_async_engine(
            settings.DATABASE_URL,
            connect_args={
                "server_settings": {
                    "application_name": "rancang-ajar-show-tables",
                }
            }
        )

        async with engine.begin() as conn:
            from sqlalchemy import text
            result = await conn.execute(text("SHOW TABLES;"))
            tables = result.fetchall()

            if tables:
                print(f"📋 Daftar tabel ({len(tables)} tabel):")
                for table in tables:
                    print(f"   - {table[0]}")
            else:
                print("📋 Tidak ada tabel yang ditemukan")

        await engine.dispose()

    except Exception as e:
        print(f"❌ Error saat mengambil daftar tabel: {e}")
        return False

    return True

def main():
    """Main function"""
    if len(sys.argv) < 2:
        print("📖 Penggunaan:")
        print("  python create_tables_fixed.py create    # Membuat semua tabel")
        print("  python create_tables_fixed.py drop      # Menghapus semua tabel (HATI-HATI!)")
        print("  python create_tables_fixed.py show      # Menampilkan daftar tabel")
        return

    command = sys.argv[1].lower()

    if command == 'create':
        asyncio.run(create_all_tables())
    elif command == 'drop':
        asyncio.run(drop_all_tables())
    elif command == 'show':
        asyncio.run(show_tables())
    else:
        print(f"❌ Perintah '{command}' tidak dikenali")
        print("✅ Perintah yang tersedia: create, drop, show")

if __name__ == "__main__":
    main()
