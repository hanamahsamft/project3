from datetime import datetime
from typing import Optional
import jdatetime


def datetime_to_jalali(dt: Optional[datetime]) -> Optional[str]:
    if dt:
        return jdatetime.datetime.fromgregorian(datetime=dt).strftime("%Y/%m/%d %H:%M:%S")
    return None


def model_to_response(instance, include_students=False):
    response = {
        "id": instance.id,
        "created_at": datetime_to_jalali(instance.created_at),
        "updated_at": datetime_to_jalali(instance.updated_at),
    }

    for attr in instance.__mapper__.columns.keys():
        if attr not in ["id", "created_at", "updated_at"]:
            response[attr] = getattr(instance, attr)

    if include_students and hasattr(instance, "students"):
        response["students"] = [model_to_response(s) for s in instance.students]

    return response
