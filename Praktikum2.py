def preprocessing_scores(scores):
    # Menghapus entri yang tidak lengkap atau memiliki nilai kosong
    scores = [(subject, score) for subject, score in scores if subject != '' and score != '']

    # Membuat dictionary untuk menyimpan nilai maksimum untuk setiap mata pelajaran
    max_scores = {}
    for subject, score in scores:
        if subject not in max_scores or int(score) > int(max_scores[subject]):
            max_scores[subject] = score

    # Mengonversi dictionary ke dalam tuple berisi pasangan mata pelajaran dan skor tertinggi
    filtered_scores = [(subject, max_score) for subject, max_score in max_scores.items()]

    return filtered_scores

def Menghitung(scores):
    # Menghitung jumlah total entri yang tersisa
    return len(scores)

def Mengurutkan(scores):
    # Mengurutkan entri berdasarkan skor dari yang terendah hingga tertinggi
    scores.sort(key=lambda x: int(x[1]))
    return scores

# Data tuple
scores = [('Matematika', '85'),
          ('Biologi', ''),
          ('Kimia', '90'),
          ('Fisika', '80'),
          ('Matematika', '88'),
          ('Biologi', '95'),
          ('', '100'),
          ('Fisika', '82')]

# Langkah a: preprocessing
filtered_scores = preprocessing_scores(scores)
print("Hasil setelah preprocessing:", filtered_scores)

# Langkah b: menghilangkan entri dengan mata pelajaran yang sama, menyisakan hanya skor tertinggi
# (Langkah ini sudah dilakukan dalam langkah a)

# Langkah c: menghitung jumlah total entri yang tersisa
total_entries = Menghitung(filtered_scores)
print("Jumlah total entri yang tersisa:", total_entries)

# Langkah d: mengurutkan entri berdasarkan skor dari yang terendah hingga tertinggi
sorted_scores = Mengurutkan(filtered_scores)
print("Hasil pengurutan entri berdasarkan skor dari yang terendah hingga tertinggi:", sorted_scores)
