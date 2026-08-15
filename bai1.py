import bcrypt


def hash_password(password: str) -> str:
    password_bytes = password.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password_bytes, salt)
    return hashed.decode("utf-8")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    plain_password_bytes = plain_password.encode("utf-8")
    hashed_password_bytes = hashed_password.encode("utf-8")

    return bcrypt.checkpw(
        plain_password_bytes,
        hashed_password_bytes
    )   



password = "Rikkei@123"

hashed_password = hash_password(password)

print(hashed_password)
print(verify_password("Rikkei@123", hashed_password))
print(verify_password("Rikkei@456", hashed_password))


# câu hỏi bổ sung
# 1. không nên lưu mật khẩu trực tiếp vào database vì: Nếu lưu mật khẩu dạng văn bản thuần túy, khi database bị lộ thì kẻ tấn công có thể đọc trực tiếp toàn bộ mật khẩu của người dùng. Băm mật khẩu giúp hạn chế rủi ro này.
# 2. cùng một mật khẩu nhưng hai lần băm tạo ra hai hash khác nhau vì: Bcrypt sử dụng Salt ngẫu nhiên cho mỗi lần băm.
# 3. Salt có tác dụng: Salt làm cho cùng một mật khẩu tạo ra các hash khác nhau. Vì vậy, kẻ tấn công không thể dễ dàng dùng một bảng Rainbow Table có sẵn để đối chiếu hash với mật khẩu gốc.

