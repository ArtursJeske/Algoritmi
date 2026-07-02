def bubble_sort(saraksts):

    print(f"Saraksta garums {len(saraksts)}")   

    for i in range(len(saraksts)):
        
        for j in range(len(saraksts) - i - 1):

            print(j)

            if saraksts[j] > saraksts[j + 1]:
                print(saraksts)
                saraksts[j], saraksts[j + 1] = saraksts[j + 1], saraksts[j]
                print(f"  -> Samainīju vietām: {saraksts}")
        print(f"Pēc {i+1}. gājiena: {saraksts}")
    return saraksts
    
saraksts = [9,8,7,6,5]
print(bubble_sort(saraksts))
