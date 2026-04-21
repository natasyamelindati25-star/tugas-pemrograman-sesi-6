while True:
    print("\nMenu:")
    print("1. Halo")
    print("2. Keluar")
    
    pilih = input("Pilih: ")
    
    if pilih == "1":
        print("Halo User")
    elif pilih == "2":
        print("Program berhenti")
        break
    else:
        print("Pilihan tidak valid")