def crc_division(data: list[str], generator: str) -> list[str]:
    gen_len = len(generator)
    data_len = len(data)
    work = data.copy()

    for i in range(data_len - gen_len + 1):
        if work[i] == "1":
            for j in range(gen_len):
                work[i + j] = "0" if work[i + j] == generator[j] else "1"

    return work


def main() -> None:
    generator = input("Enter the generation polynomial: ").strip()
    gen_len = len(generator)
    print(f"Generator polynomial is CRC-CCITT: {generator}")

    message = input("Enter the message: ").strip()
    msg_len = len(message)

    
    appended = list(message) + ["0"] * (gen_len - 1)
    print("\nMessage polynomial appended with zeros:")
    print("".join(appended))

    
    remainder_work = crc_division(appended, generator)

    
    checksum_len = gen_len - 1
    checksum = "".join(remainder_work[msg_len : msg_len + checksum_len]) if checksum_len > 0 else ""
    print("Checksum (remainder):")
    print(checksum)

   
    transmitted = message + checksum
    print("\nMessage with checksum appended:")
    print(transmitted)

    
    received = input("Enter the received message: ").strip()
    checked_work = crc_division(list(received), generator)
    remainder_tail = checked_work[len(received) - checksum_len :] if checksum_len > 0 else []

    has_error = any(bit != "0" for bit in remainder_tail)
    if not has_error:
        print("Received polynomial is error-free")
    else:
        print("Received polynomial contains error")


if __name__ == "__main__":
    main()