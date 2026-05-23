class Product : 
    def __init__(self, kodeBarang : int, nama : str, harga : float, Jumlah : int):
        self.kodeBarang = kodeBarang
        self.namaBarang = nama
        self.hargaBarang = harga
        self.__jumlah = Jumlah
        
    def tambahBarang(self, jumlah : int):
        self.__jumlah += jumlah
        print(f"Penambahan barang sebanyak {jumlah} berhasil!")
    
    def barangKeluar(self, jumlah : int):
        if self.__jumlah >= jumlah:
            self.__jumlah -= jumlah
            print(f"Pengeluaran barang sebanyak {jumlah} berhasil!")
        else:
            print("Stok barang tidak mencukupi untuk pengeluaran.") 
            
    def jumlah(self) -> int:
        return self.__jumlah
    
    def __str__(self):
        return (f"Kode Barang: {self.kodeBarang}, Nama Barang: {self.namaBarang}, Harga Barang: {self.hargaBarang}, Jumlah: {self.__jumlah}")

prod1 = Product(11, "detergent XXL", 15550, 54)
print(prod1)

prod1.tambahBarang(24)
print("Jumlah produk sekarang : ", prod1.jumlah())

prod1.barangKeluar(55)
print("Jumlah produk sekarang : ", prod1.jumlah())