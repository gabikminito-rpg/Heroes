# movimientos de cada titán (los escribe tt72_datos.js; an.json sale de ahí)
import json,os
D={k:dict(an=v) for k,v in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'an.json'))).items()}
