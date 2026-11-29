from django.db import models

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

class Post(models.Model):
    title = models.CharField("Заголовок", max_length=200)
    text = models.TextField("Текст")
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="posts",
        verbose_name="Категория"
    )

    class Meta:
        verbose_name = "Публикация"
        verbose_name_plural = "Публикации"
        ordering = ["-id"]

    def __str__(self):
        return self.title

# --- Конспект команд оболочки shell_plus для houmwork №52 ---
# Category.objects.count() - считает общее количество записей (строк) в таблице категорий.
# Category.objects.create(name="...", slug="...", description="...") - создает новую категорию, сохраняет ее в базу данных и возвращает объект этой категории
# cat = Category.objects.get(slug="...") - ищет в базе ровно одну запись по указанному условию (в данном случае по уникальному slug)
# Post.objects.create(title="...", text="...", category=cat) - создает новую публикацию и сохраняет её. В поле category мы передаем объект категории (переменную cat), который нашли в шаге 3
# Post.objects.count() - считает общее количество публикаций в базе.
# Category.objects.get(slug="appliances").posts.count() - Работа обратной связи через related_name="posts"
# Post.objects.get(title="...").category.name - работает связь "вперед" (от поста к категории)