BASE62 = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"


class Base62Encoder:
    @staticmethod
    def encode(num: int) -> str:
        if num == 0:
            return "0"

        result = []
        while num > 0:
            result.append(BASE62[num % 62])
            num //= 62

        return ''.join(reversed(result))
