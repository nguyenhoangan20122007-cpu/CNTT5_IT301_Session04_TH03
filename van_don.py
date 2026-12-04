import re

SAMPLE_PARCELS = [["JT8402193752", "Nguyễn Hoài An"], ["JT5120064380", "Trần Bảo Ngọc"], ["JT7301182643", "Lê Quốc Huy"]]


def make_parcels():
    return [p[:] for p in SAMPLE_PARCELS]


def clean(text):
    if len(text) <= 1:
        if text == "-" or text.isspace():
            return ""
        return text.upper()
    middle = len(text) // 2
    return clean(text[:middle]) + clean(text[middle:])


def luhn_sum(digits, double):
    if not digits:
        return 0
    value = int(digits[-1])
    if double:
        value *= 2
        if value > 9:
            value -= 9
    return value + luhn_sum(digits[:-1], not double)


def check_digit(body):
    if not re.fullmatch(r"[0-9]{9}", body):
        raise ValueError("Cần đúng 9 chữ số")
    return -luhn_sum(body, True) % 10


def normalize(text):
    code = clean(text)
    if not re.fullmatch(r"JT[0-9]{10}", code):
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")
    return code


def is_valid(code):
    return luhn_sum(code[2:], False) % 10 == 0


def invalid_codes(codes):
    if not codes:
        return []
    if len(codes) == 1:
        original = codes[0].strip()
        try:
            code = normalize(original)
        except ValueError:
            return [original]
        return [] if is_valid(code) else [original]

    middle = len(codes) // 2
    return invalid_codes(codes[:middle]) + invalid_codes(codes[middle:])


def _has_parcel(parcels, code, start, stop):
    if start == stop:
        return False
    middle = (start + stop) // 2
    return (
        parcels[middle][0] == code
        or _has_parcel(parcels, code, start, middle)
        or _has_parcel(parcels, code, middle + 1, stop)
    )


def receive(parcels, code_text, name):
    code = normalize(code_text)
    if not is_valid(code):
        raise ValueError("Mã vận đơn sai chữ số kiểm tra")
    if _has_parcel(parcels, code, 0, len(parcels)):
        raise ValueError(f"Mã {code} đã được nhận")
    name = name.strip()
    if not name:
        raise ValueError("Người nhận không được để trống")
    parcel = [code, name]
    parcels.append(parcel)
    return parcel
