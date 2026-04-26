import requests
from model import predict, fit, ALPHA

REQUEST_URL = lambda start_date, end_date:  f"https://economia.awesomeapi.com.br/USD-BRL/100?start_date={start_date.strftime("%Y%m%d")}&end_date={end_date.strftime("%Y%m%d")}"
def init_simulation(start_date, end_date, rng:int):
    try:
        response = requests.get(REQUEST_URL(start_date, end_date))
        if response.status_code != 200:
            raise Exception(response.json()["message"])

        cotations = response.json()
        cotations = [cot["pctChange"] for cot in response.json()]
        ranges = []

        for i in range(0, len(cotations), rng):
            ranges.append(cotations[i: i+rng])

        trades = 0
        rights = 0
        
        print(ranges)

        for i, r in enumerate(ranges):
            fit(r)
            predict()

            true_alpha = 1 if sum(map(float, r)) > 0 else 0
            if true_alpha == ALPHA:
                rights += 1
            trades += 1

        print(f"RIGHT RATE: {rights/trades}")


    except Exception as err:
        print(err)
        print("Could not make successful request")

    finally:
        print("Exiting")
