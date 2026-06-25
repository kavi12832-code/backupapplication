from apscheduler.schedulers.blocking import BlockingScheduler
from services.backup_service import run_backup

scheduler = BlockingScheduler()

# Daily Backup
scheduler.add_job(
    run_backup,
    trigger='cron',
    hour=1,
    minute=0,
    id='daily_backup'
)

# Weekly Backup (Sunday 2 AM)
scheduler.add_job(
    run_backup,
    trigger='cron',
    day_of_week='sun',
    hour=2,
    minute=0,
    id='weekly_backup'
)

# Monthly Backup (1st day of month)
scheduler.add_job(
    run_backup,
    trigger='cron',
    day=1,
    hour=3,
    minute=0,
    id='monthly_backup'
)

# Quarterly Backup (Jan, Apr, Jul, Oct)
scheduler.add_job(
    run_backup,
    trigger='cron',
    month='1,4,7,10',
    day=1,
    hour=4,
    minute=0,
    id='quarterly_backup'
)

print("Backup Scheduler Started...")
scheduler.start()