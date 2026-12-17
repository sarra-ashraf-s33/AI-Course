from abc import ABC ,abstractmethod 
import csv 
import json 
import requests


class dataset(ABC) :
    def __init__(self,source):
        self.source=source
        self.rows=[]

    @abstractmethod
    def load(self):
        pass


class CSV_dataset(dataset):
    def load(self):
        with open(self.source ,encoding="utf-8" ) as f :
            self.rows = list(csv.DictReader(f))
        return self.rows

class Json_dataset(dataset):
    def load(self):
        with open(self.source ,encoding="utf-8" ) as f :
            self.rows = json.load(f)
        return self.rows

class API_dataset(dataset):
    def load(self):
        response=requests.get(self.source,timeout=10)  
        self.rows=response.json()
        return self.rows

