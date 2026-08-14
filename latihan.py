#class hashtable
class HashTable:
    def __init__(self, size=10):
        self.size = size

        # membuat bucket kosong
        self.table = []

        for i in range(size):
            self.table.append([])

    #fungsi hash
    def hash_function(self, kode):
        total = 0

        for char in kode:
            total += ord(char)

        return total % self.size

    # =========================
    # INSERT DATA
    # =========================
    def insert(self, kode, judul):
        index = self.hash_function(kode)

        bucket = self.table[index]

        # cek apakah kode sudah ada
        for data in bucket:
            if data[0] == kode:
                data[1] = judul
                print(f"Data {kode} berhasil diupdate")
                return

        # jika belum ada
        bucket.append([kode, judul])
        print(f"Data {kode} berhasil ditambahkan")

    #fungsi mencari data
    def search(self, kode):
        index = self.hash_function(kode)

        bucket = self.table[index]

        for data in bucket:
            if data[0] == kode:
                print(f"{kode} : {data[1]}")
                return

        print("Buku tidak ditemukan")

    #fungsi delete data
    def delete(self, kode):
        index = self.hash_function(kode)

        bucket = self.table[index]

        for data in bucket:
            if data[0] == kode:
                bucket.remove(data)
                print(f"Data {kode} berhasil dihapus")
                return

        print("Buku tidak ditemukan")

    #display hash table
    def display(self):
        print("\n=== ISI HASH TABLE ===")

        for i in range(self.size):
            print(f"Bucket {i} : ", end="")

            if len(self.table[i]) == 0:
                print("Kosong")

            else:
                for data in self.table[i]:
                    print(f"[{data[0]} : {data[1]}]", end=" ")

                print()


#program utama
perpustakaan = HashTable()

#memasukkan data awal
perpustakaan.insert("BK111", "Mahir C++ Dalam Satu Jam")
perpustakaan.insert("BK222", "Python Dasar")
perpustakaan.insert("BK333", "Matematika Diskrit")
perpustakaan.insert("BK444", "Atomic Habits")
perpustakaan.insert("BK555", "Algoritma Pemrograman")

#display awal
perpustakaan.display()

#memasukkan sata baru
perpustakaan.insert("BK045", "Mein Kampf")

#update data
perpustakaan.insert("BK111", "Bumi Manusia")

#display setelah di-update
perpustakaan.display()

#mencari data
print("\n=== SEARCH DATA ===")
perpustakaan.search("BK222")
perpustakaan.search("BK999")

#delete data
print("\n=== DELETE DATA ===")
perpustakaan.delete("BK333")

#display terakhir
perpustakaan.display()