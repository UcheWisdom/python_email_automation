from datetime import datetime, timedelta
from apscheduler.schedulers.blocking import BlockingScheduler

# Create the scheduler
scheduler = BlockingScheduler()

# Calculate a time 10 seconds from now
scheduled_time = datetime.now() + timedelta(seconds=10)

# Create a scheduled job
def send_test_message():
    print("Scheduled task executed successfully!")

# Register the job
scheduler.add_job(
    send_test_message,
    trigger="date",
    run_date=scheduled_time
)

print(f"Task scheduled for: {scheduled_time}")

# Start the scheduler
scheduler.start()