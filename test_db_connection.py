#!/usr/bin/env python3
"""
Script untuk test koneksi database dan debugging
"""
import asyncio
import sys
import os

# Add the app directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'app'))

async def test_connection():
    """Test basic database connection"""
    try:
        from app.cores.config import settings
        print(f"🔍 Testing connection to: {settings.DATABASE_URL[:50]}...")
        
        from sqlalchemy.ext.asyncio import create_async_engine
        
        # Use URL as-is since we have proper CockroachDB driver
        database_url = settings.DATABASE_URL
        print(f"🔗 Using URL: {database_url[:50]}...")
        
        engine = create_async_engine(database_url, echo=True)
        
        async with engine.begin() as conn:
            print("✅ Connection successful!")
            
            # Test basic query
            from sqlalchemy import text
            result = await conn.execute(text("SELECT version();"))
            version = result.fetchone()
            print(f"📋 Database version: {version[0] if version else 'Unknown'}")
            
            # Try to show existing tables
            try:
                result = await conn.execute(text("SHOW TABLES;"))
                tables = result.fetchall()
                print(f"📊 Existing tables: {len(tables)}")
                for table in tables[:5]:  # Show first 5
                    print(f"   - {table[0]}")
            except Exception as e:
                print(f"⚠️  Could not list tables: {e}")
        
        await engine.dispose()
        return True
        
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        return False

if __name__ == "__main__":
    success = asyncio.run(test_connection())
    if success:
        print("\n🎉 Database connection test successful!")
    else:
        print("\n💥 Database connection test failed!")
