from django.db import models
from django.contrib.auth.models import User

class PageView(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Пользователь"
    )
    ip_address = models.GenericIPAddressField(
        null=True,
        blank=True,
        verbose_name="IP-адрес"
    )
    url = models.TextField(blank=True, verbose_name="URL страницы")
    viewed_at = models.DateTimeField(auto_now_add=True, verbose_name="Время просмотра")
    session_key = models.CharField(max_length=50, null=True, blank=True, verbose_name="Ключ сессии")
    user_agent = models.TextField(null=True, blank=True, verbose_name="User-Agent")
    method_http = models.CharField(max_length=10, blank=True, verbose_name="Метод http запроса")
    browser = models.CharField(max_length=50, blank=True, verbose_name="Браузер")
    os = models.CharField(max_length=50, blank=True, verbose_name="ОС")
    device = models.CharField(max_length=20, blank=True, verbose_name="Тип устройства")
    width = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name="Ширина экрана")
    height = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name="Высота экрана")

    class Meta:
        verbose_name = "Просмотр страницы"
        verbose_name_plural = "Просмотры страниц"
        indexes = [
            models.Index(fields=['viewed_at']),
            models.Index(fields=['url']),
        ]

    def __str__(self):
        return f"{self.url} — {self.viewed_at.strftime('%Y-%m-%d %H:%M')}"
