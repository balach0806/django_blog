from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Category(models.Model):
    name = models.CharField("Название", max_length=100)
    slug = models.SlugField("Адрес", unique=True)
    description = models.TextField("Описание", blank=True)

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Tag(models.Model):
    name = models.CharField("Название", max_length=100)
    slug = models.SlugField("Адрес", unique=True, allow_unicode=True)

    class Meta:
        verbose_name = "Тег"
        verbose_name_plural = "Теги"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Post(models.Model):
    class Status(models.TextChoices):
        DRAFT = "draft", "Черновик"
        PUBLISHED = "published", "Опубликован"

    title = models.CharField("Заголовок", max_length=200)
    text = models.TextField("Текст")
    slug = models.SlugField("Адрес", blank=True, allow_unicode=True)
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="posts",
        verbose_name="Категория",
    )
    tags = models.ManyToManyField(Tag, blank=True, related_name="posts")
    status = models.CharField(
        "Статус",
        max_length=10,
        choices=Status.choices,
        default=Status.DRAFT,
    )
    views = models.PositiveIntegerField("Просмотры", default=0)
    rating = models.PositiveSmallIntegerField(
        "Рейтинг",
        null=True,
        blank=True,
        validators=[MinValueValidator(1), MaxValueValidator(5)],
    )
    description = models.TextField("Описание", blank=True, default="")
    author = models.CharField("Автор", max_length=100, blank=True, default="")
    image = models.ImageField("Изображение", upload_to="posts/", blank=True, null=True)
    created_at = models.DateTimeField("Создано", auto_now_add=True)
    updated_at = models.DateTimeField("Обновлено", auto_now=True)

    class Meta:
        verbose_name = "Блок"
        verbose_name_plural = "Блоки"
        ordering = ["-id"]

    def __str__(self):
        return self.title