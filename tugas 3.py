class Matriks:
    def __init__(self, baris, kolom, data=None):
        self.baris = baris
        self.kolom = kolom
        if data is None:
            self.data = [[0 for _ in range(kolom)] for _ in range(baris)]
        else:
            self.data = data

    @classmethod
    def dari_daftar(cls, data):
        baris = len(data)
        kolom = len(data[0]) if baris else 0
        return cls(baris, kolom, [list(baris_data) for baris_data in data])

    @classmethod
    def nol(cls, baris, kolom):
        return cls(baris, kolom)

    
    @classmethod
    def dari_baris(cls, nilai):
        return cls.dari_daftar([nilai])

    
    @classmethod
    def dari_kolom(cls, nilai):
        return cls.dari_daftar([[v] for v in nilai])

    @classmethod
    def diagonal(cls, nilai):
        n = len(nilai)
        return cls.dari_daftar([[nilai[i] if i == j else 0 for j in range(n)] for i in range(n)])

    @classmethod
    def segitiga_atas(cls, nilai):
        n = len(nilai)
        return cls.dari_daftar([[nilai[i][j] if i <= j else 0 for j in range(n)] for i in range(n)])

    @classmethod
    def segitiga_bawah(cls, nilai):
        n = len(nilai)
        return cls.dari_daftar([[nilai[i][j] if i >= j else 0 for j in range(n)] for i in range(n)])

    @classmethod
    def identitas(cls, n):
        return cls.dari_daftar([[1 if i == j else 0 for j in range(n)] for i in range(n)])

    def __str__(self):
        return "\n".join(" ".join(str(x) for x in baris) for baris in self.data)


A = Matriks.nol(3, 3)
B = Matriks.dari_baris([1, 2, -1])  
C = Matriks.dari_kolom([2, 3])      
D = Matriks.dari_daftar([[1, 3], [-2, 5]])
E = Matriks.diagonal([2, 7, 5])
F = Matriks.segitiga_atas([[0, 2, 4], [0, 0, 1], [0, 0, 0]])
G = Matriks.segitiga_bawah([[2, 0, 0], [4, 3, 0], [11, 8, 5]])
I = Matriks.identitas(3)

print("A = matriks nol:")
print(A)
print()
print("B = matriks baris:")
print(B)
print()
print("C = matriks kolom:")
print(C)
print()
print("D = matriks persegi:")
print(D)
print()
print("E = matriks diagonal:")
print(E)
print()
print("F = matriks segitiga atas:")
print(F)
print()
print("G = matriks segitiga bawah:")
print(G)
print()
print("I = matriks identitas:")
print(I)