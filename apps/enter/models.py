from django.db import models

class CompanyInfo(models.Model):
    name = models.CharField(max_length=255, verbose_name="Название компании")
    about = models.TextField(verbose_name="Краткое описание компании")
    logo = models.ImageField(upload_to='company_logo/', verbose_name="Логотип компании")
    address = models.CharField(max_length=255, verbose_name="Адрес компании")
    email = models.EmailField(verbose_name="Контактный email")
    phone = models.CharField(max_length=50, verbose_name="Номер телефона")
    working_hours = models.CharField(max_length=100, verbose_name="Время работы")

    class Meta:
        verbose_name = "Информация о компании"
        verbose_name_plural = "Информация о компании"