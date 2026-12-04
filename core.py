import json
from pathlib import Path
from datetime import date
from dataclasses import dataclass
PRESETS = {'Earthquake':['Family meeting plan','Water supply','Flashlight','First aid kit','Emergency contact list'], 'Flood':['Local alerts enabled','Family evacuation plan','Water supply','Document copies','Emergency contact list'], 'Fire':['Smoke alarms checked','Family exit plan','Meeting point agreed','Emergency contact list'], 'Power outage':['Flashlight','Spare batteries','Charged power bank','Water supply','Emergency contact list']}
@dataclass
class Supply:
    name: str
    expiry: str
    def status(self):
        days=(date.fromisoformat(self.expiry)-date.today()).days
        return 'Expired' if days<0 else 'Due soon' if days<=30 else 'Current'
def score(items):
    return round(100*sum(items.values())/len(items)) if items else 0
def load(path):
    try: return json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError, ValueError): return {'checks':{},'contacts':[], 'supplies':[]}
def save(path,data):
    Path(path).write_text(json.dumps(data,indent=2),encoding='utf-8')
def add_unique(items,name):
    name=name.strip()
    if not name or any(k.casefold()==name.casefold() for k in items): return False
    items[name]=False
    return True
