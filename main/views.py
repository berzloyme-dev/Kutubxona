from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from .models import *

# ---------------- Bosh sahifa ----------------
def home_view(request):
    return render(request, 'home.html')


# ---------------- Talabalar ro'yxati ----------------
def student_view(request):
    if request.method=="GET":
        students = Talaba.objects.all()
        context = {
            "students": students,
        }
        return render(request, "students.html", context)
    Talaba.objects.create(
        ism=request.POST.get('ism'),
        guruh=request.POST.get('guruh'),
        kurs=request.POST.get('kurs'),
        Kitob_soni=request.POST.get('kitob_soni'),
    )
    return redirect('/students')


# ---------------- Talaba batafsil sahifa ----------------
def student_details_view(request, student_id):
    student = get_object_or_404(Talaba, id=student_id)
    context = {
        "student": student
    }
    return render(request, "student-details.html", context)


# ---------------- Mualliflar ro'yxati ----------------
def author_view(request):
    authors = Muallif.objects.all()
    context = {
        "authors": authors,
    }
    return render(request, "authors.html", context)


# ---------------- Muallif batafsil sahifa ----------------
def author_detail_view(request, pk):
    author = get_object_or_404(Muallif, id=pk)

    # Muallifga tegishli kitoblarni olish
    kitoblar = author.kitob_set.all()

    context = {
        "author": author,
        "kitoblar": kitoblar
    }
    return render(request, "authors-details.html", context)

# 3. Hamma kitoblarni chiqarish
def books_view(request):
    if request.method == "GET":
        books = Kitob.objects.all()
        mualliflar = Muallif.objects.all()
        return render(request, "books.html", {"books": books, "mualliflar": mualliflar})
    Kitob.objects.create(
        nom=request.POST.get('nom'),
        janr=request.POST.get('janr'),
        sahifa=request.POST9.get('sahifa'),
        muallif=Muallif.objects.get(id=request.POST.get('muallif')),
    )
    return redirect('/books')


# 4. Tanlangan kitob ma'lumotlari
def book_detail_view(request, pk):
    book = get_object_or_404(Kitob, id=pk)
    return render(request, "book_detail.html", {"book": book})


# 5. Hamma recordlar
def records_view(request):
    records = Record.objects.all()
    return render(request, "records.html", {"records": records})


# 6. Tirik mualliflar
def alive_authors_view(request):
    authors = Muallif.objects.filter(tirik=True)
    return render(request, "alive_authors.html", {"authors": authors})


# 7. Sahifasi eng katta 3 ta kitob
def top3_books_view(request):
    books = Kitob.objects.order_by('-sahifa')[:3]
    return render(request, "top3_books.html", {"books": books})


# 8. Eng ko‘p kitob yozgan 3 ta muallif
def top3_authors_view(request):
    authors = Muallif.objects.order_by('-kitob_soni')[:3]
    return render(request, "top3_authors.html", {"authors": authors})


# 9. Olingan sanasi bo‘yicha eng oxirgi 3 record
def latest3_records_view(request):
    records = Record.objects.order_by('-olingan_sana')[:3]
    return render(request, "latest3_records.html", {"records": records})


# 10. Tirik mualliflarning kitoblari
def alive_authors_books_view(request):
    books = Kitob.objects.filter(muallif__tirik=True)
    return render(request, "alive_authors_books.html", {"books": books})


# 11. Hamma "badiiy" janrdagi kitoblar
def badiiy_books_view(request):
    books = Kitob.objects.filter(janr__icontains="badiiy")
    return render(request, "badiiy_books.html", {"books": books})


# 12. Yoshi eng katta 3 muallif
def eldest3_authors_view(request):
    authors = Muallif.objects.order_by('tugilgan_sana')[:3]
    return render(request, "eldest3_authors.html", {"authors": authors})


# 13. Kitob soni < 10 bo‘lgan mualliflarning barcha kitoblari
def authors_books_under10(request):
    books = Kitob.objects.filter(muallif__kitob_soni__lt=10)
    return render(request, "authors_books_under10.html", {"books": books})


# 14. Bitta record ma'lumotlari
def record_detail_view(request, pk):
    record = get_object_or_404(Record, id=pk)
    return render(request, "record_detail.html", {"record": record})


# 15. Bitiruvchi studentlarga tegishli recordlar (4-kurs)
def graduate_records_view(request):
    records = Record.objects.filter(talaba__kurs=4)
    return render(request, "graduate_records.html", {"records": records})

def all_authors(request):
    authors = Muallif.objects.all()
    return render(request, 'all_authors.html', {'authors': authors})
