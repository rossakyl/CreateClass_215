class PersegiPanjang:
    def _init_(self, panjang, lebar):
        #atribut. Konstruktor untuk menginisialisasi panjang dan lebar
        self.panjang = panjang
        self.lebar = lebar

    def hitung_keliling(self):
        # Method (fungsi) untuk menghitung keliling
        return 2 * (self.panjang + self.lebar)  
    
    def luas(self):
        # Method (fungsi) untuk menghitung luas
        return self.panjang * self.lebar
    
    def _str_(self):
        # Method ini digunakan agar objek bisa ditampilkan dalam bentuk string yang mudah dibaca
        return f"Persegi Panjang dengan panjang {self.panjang} dan lebar {self.lebar} cm"
    
try:
    panjang_input = int(input("Masukkan panjang (cm): "))
    lebar_input = int(input("Masukkan lebar (cm): "))

    pp = PersegiPanjang(panjang_input, lebar_input)
    print("Keliling:", pp.keliling(), "cm")
    print("Luas:", pp.luas(), "cm^2")

except ValueError:
    print("Input harus berupa angka.")