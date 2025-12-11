from django.db import models


class Talaba(models.Model):
    ism = models.CharField(max_length=50)
    guruh = models.CharField(max_length=100)
    kurs = models.IntegerField()
    Kitob_soni = models.IntegerField()

    def __str__(self):
        return self.ism

    class Meta:
        verbose_name = 'Talaba'
        verbose_name_plural = 'Talabalar'


class Muallif(models.Model):
    JINS_CHOICES = (
        ('Erkak', 'Erkak'),
        ('Ayol', 'Ayol'),
    )
    ism = models.CharField(max_length=100)
    jins = models.CharField(max_length=100, choices=JINS_CHOICES)
    tugilgan_sana = models.DateField()
    kitob_soni = models.IntegerField(default=0)
    tirik = models.BooleanField(default=True)

    def __str__(self):
        return self.ism

    class Meta:
        verbose_name = 'Muallif'
        verbose_name_plural = 'Mualliflar'


class Kitob(models.Model):
    nom = models.CharField(max_length=150)
    janr = models.CharField(max_length=100)
    sahifa = models.IntegerField()
    muallif = models.ForeignKey(Muallif, on_delete=models.CASCADE)

    def __str__(self):
        return self.nom

    class Meta:
        verbose_name = 'Kitob'
        verbose_name_plural = 'Kitoblar'


class Admin(models.Model):  # Kutubxonachi
    ism = models.CharField(max_length=100)
    ish_vaqti = models.CharField(max_length=100)

    def __str__(self):
        return self.ism

    class Meta:
        verbose_name = 'Kutubxonachi'
        verbose_name_plural = 'Kutubxonachilar'


class Record(models.Model):
    talaba = models.ForeignKey(Talaba, on_delete=models.CASCADE)
    kitob = models.ForeignKey(Kitob, on_delete=models.CASCADE)
    admin = models.ForeignKey(Admin, on_delete=models.CASCADE)
    olingan_sana = models.DateField()
    qaytarish_sana = models.DateField()

    def __str__(self):
        return f"{self.talaba} - {self.kitob}"

    class Meta:
        verbose_name = 'Record'
        verbose_name_plural = 'Records'
