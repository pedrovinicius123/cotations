from datetime import datetime, timedelta
from simulation import init_simulation

if __name__ == '__main__':
    start_date = datetime(year=2020, month=4, day=2)
    end_date = start_date + timedelta(hours=2)
    print(start_date, end_date)
    init_simulation(start_date, end_date, 2)
