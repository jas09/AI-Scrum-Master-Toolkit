from services.database_service import (create_tables,get_all_retrospectives)

create_tables()

print("Database initialized successfully!")

records = get_all_retrospectives()

print("Existing records:", records)