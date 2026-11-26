"""اسکریپت migration: ایجاد/به‌روزرسانی جداول پایگاه داده.

استفاده:
    python scripts/migrate.py

این اسکریپت همان db.init_db() را فراخوانی می‌کند اما به‌عنوان اسکریپت
مستقل قابل اجراست تا کاربر قبل از اولین اجرای اصلی، DB را آماده کند.
"""
import sys
import os
from pathlib import Path

# اضافه کردن پوشه‌ی ریشه پروژه به sys.path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import db

if __name__ == "__main__":
    print("→ Creating database tables...")
    db.init_db()
    print("✓ Migration complete.")
    print()
    print("جداول ایجاد شده:")
    print("  - instruments    لیست نمادها")
    print("  - daily_quotes   قیمت‌های روزانه")
    print("  - financials     صورت‌های مالی فصلی")
    print("  - rankings       رتبه‌بندی روزانه")
    print("  - run_log        لاگ اجراها")
    print()
    print("اکنون می‌توانید اجرا کنید:")
    print("  python main.py --stage=scrape")
