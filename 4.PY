def calc_bundled_temp(n, temp_str):
    # Masalan: "10*C" → 10 ni ajratib olish
    base_temp = float(temp_str.replace("*C", ""))

    # Formula: T * (1.1)^n
    final_temp = base_temp * (1.1 ** n)

    # 1 xonali kasrgacha yaxlitlash
    final_temp = round(final_temp, 1)

    return f"{final_temp}*C"
