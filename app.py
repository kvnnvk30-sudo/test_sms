import requests


class ExchangeRateWrapper:
    def exchange_rate(self)->float:
        res=requests.get("https://api.exchangerate/v1/latest?base=USD")
        data = res.json()
        print(data)
        return data["rates"]["RUB"]


class CurrencyConverter:
    def __init__(self,api_service):
        self.api_service = api_service

    def currency_converter(self,amount:float)->float:
        rete=self.api_service.exchange_rate()
        return rete * amount
