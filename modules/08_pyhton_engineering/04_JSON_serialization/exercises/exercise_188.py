# Module 08.4 — JSON & Serialization

## EXERCISE 188 - Unsupported types and custom serialization

# EXERCISE 188.1 - Prediction

import json
from datetime import datetime

data = {
    'name': 'transaction',
    'created_at': datetime(2026, 12, 15, 14, 30)
}

json.dumps(data)

# 1. Czy serializacja się powiedzie?
# - Serializacja nie powiedzie się. -> Wyjątek: TypeError.
# - datetime jest standardowym typem Pythona, ale nie należy do typów obsługiwanych domyślnie przez JSON encoder. Same: np. set, Path czy własnych instancji klas.

# 2. Jaki wyjątek zostanie zgłoszony?
# hmn, zgaduje ze powinien byc TypeError. Tak samo gdyby byl set.

# 3. Dlaczego datetime sprawia problem, skoro jest standardowym typem Pythona?
# poniewaz nie jest standardowym typem JSONa

# EXERCISE 188.2 - Custom serialization

def serialize_custom(value):
    if isinstance(value, datetime):
        return value.isoformat()

    raise TypeError(f'Unsupported type: {type(value).__name__}')

json.dumps(data, default=serialize_custom)

# predict:
'{ "name": "transaction", "created_at": "2026-12-15T14:30:00" }'

# 1. Co dokładnie otrzymuje serialize_custom() jako argument?
# wartosc: datetime(2026, 12, 15, 14, 30) nalezaca do klucza 'created_at'

# 2. Czy funkcja zostanie wywołana dla name?
# nie, poniewaz wartosc klucza name, jest natywnie obslugiwana przez parser do JSON

# 3. Dlaczego na końcu funkcji znajduje się raise TypeError?
# To zabezpieczenie przed przypadkową serializacją nieznanych typów.
# Bez raise, Encoder potraktuje to None jako JSON null. To mogłoby prowadzić do cichej utraty informacji.
# Dlatego jawne:    raise TypeError(...)     jest dobrym kontraktem.

