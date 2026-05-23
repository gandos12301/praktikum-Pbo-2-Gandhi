class ATM:
    def __init__(self, pin, location, bank_name):
        self.__pin = pin
        self.__location = location
        self.__bank_name = bank_name
        self.__language = 'English'
    
    def validate_pin(self, pin):
        if pin == self.__pin:
            return True
        else:
            return False
    
    def select_language(self, lang):
        self.__language = lang
    
    def display(self):
        info = f"""
        ===== INFORMASI ATM =====
        PIN: {'*' * len(str(self.__pin))}
        Lokasi: {self.__location}
        Nama Bank: {self.__bank_name}
        Bahasa: {self.__language}
        =======================
        """
        return info


if __name__ == "__main__":
    atm1 = ATM(pin=1234, location="Jakarta Pusat", bank_name="Bank Indonesia")
    
    print("=== PROGRAM SIMULASI ATM ===\n")
    
    print("Test 1: Menampilkan Informasi ATM")
    print(atm1.display())
    
    print("\nTest 2: Validasi PIN")
    pin_input = int(input("Masukkan PIN: "))
    result = atm1.validate_pin(pin_input)
    
    if result:
        print("✓ PIN Benar! Akses Diizinkan")
    else:
        print("✗ PIN Salah! Akses Ditolak")
    
    print("\nTest 3: Pemilihan Bahasa")
    print("Pilih Bahasa:")
    print("1. English")
    print("2. Bahasa Indonesia")
    print("3. 中文 (Mandarin)")
    
    pilihan = input("Masukkan pilihan (1-3): ")
    
    if pilihan == "1":
        atm1.select_language("English")
    elif pilihan == "2":
        atm1.select_language("Bahasa Indonesia")
    elif pilihan == "3":
        atm1.select_language("中文 (Mandarin)")
    else:
        print("Pilihan tidak valid")
    
    print(f"Bahasa dipilih: {atm1._ATM__language}")
    
    print("\nTest 4: Informasi ATM Setelah Perubahan")
    print(atm1.display())