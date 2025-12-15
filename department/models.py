from django.db import models


class Room(models.Model):
    """Преподавательская аудитория."""

    name = models.CharField("Номер аудитории", max_length=20)
    floor = models.PositiveIntegerField("Этаж", blank=True, null=True)
    notes = models.CharField("Примечание", max_length=200, blank=True)

    class Meta:
        verbose_name = "аудитория"
        verbose_name_plural = "аудитории"

    def __str__(self):
        return self.name


class Workplace(models.Model):
    """Рабочее место в аудитории."""

    room = models.ForeignKey(Room, verbose_name="Аудитория", on_delete=models.PROTECT)
    code = models.CharField("Обозначение места", max_length=50)
    computer_available = models.BooleanField("Есть компьютер", default=False)

    class Meta:
        verbose_name = "рабочее место"
        verbose_name_plural = "рабочие места"
        unique_together = ("room", "code")

    def __str__(self):
        return "%s — %s" % (self.room, self.code)


class Teacher(models.Model):
    """Преподаватель кафедры."""

    first_name = models.CharField("Имя", max_length=50)
    last_name = models.CharField("Фамилия", max_length=50)
    middle_name = models.CharField("Отчество", max_length=50, blank=True)

    position = models.CharField("Должность", max_length=100)
    rate = models.DecimalField(
        "Ставка",
        max_digits=3,
        decimal_places=2,
        help_text="Например, 1.00 — полная, 0.50 — полставки",
    )
    workplace = models.OneToOneField(
        Workplace,
        verbose_name="Рабочее место",
        on_delete=models.PROTECT,
        related_name="teacher",
    )

    class Meta:
        verbose_name = "преподаватель"
        verbose_name_plural = "преподаватели"
        ordering = ["last_name", "first_name"]

    def __str__(self):
        fio = "%s %s" % (self.last_name, self.first_name)
        if self.middle_name:
            fio += " " + self.middle_name
        return fio


class Discipline(models.Model):
    """Дисциплина, преподаваемая на кафедре."""

    name = models.CharField("Название дисциплины", max_length=200)
    code = models.CharField("Код дисциплины", max_length=50, blank=True)

    class Meta:
        verbose_name = "дисциплина"
        verbose_name_plural = "дисциплины"
        ordering = ["name"]

    def __str__(self):
        return self.name


class TeacherDiscipline(models.Model):
    """Связь преподавателя и дисциплины."""

    teacher = models.ForeignKey(
        Teacher, verbose_name="Преподаватель", on_delete=models.CASCADE
    )
    discipline = models.ForeignKey(
        Discipline, verbose_name="Дисциплина", on_delete=models.CASCADE
    )
    role = models.CharField(
        "Роль",
        max_length=100,
        blank=True,
        help_text="Напр., лектор, семинарист и т.п.",
    )

    class Meta:
        verbose_name = "дисциплина преподавателя"
        verbose_name_plural = "дисциплины преподавателей"
        unique_together = ("teacher", "discipline", "role")

    def __str__(self):
        return "%s — %s" % (self.teacher, self.discipline)


class DutyType(models.Model):
    """Тип дополнительной работы (кураторство, практика и т.п.)."""

    name = models.CharField("Вид работы", max_length=200)
    description = models.TextField("Описание", blank=True)

    class Meta:
        verbose_name = "вид дополнительной работы"
        verbose_name_plural = "виды дополнительной работы"

    def __str__(self):
        return self.name


class DutyAssignment(models.Model):
    """Назначение дополнительной работы конкретному преподавателю."""

    teacher = models.ForeignKey(
        Teacher, verbose_name="Преподаватель", on_delete=models.CASCADE
    )
    duty_type = models.ForeignKey(
        DutyType, verbose_name="Вид работы", on_delete=models.PROTECT
    )
    start_date = models.DateField("Дата начала", blank=True, null=True)
    end_date = models.DateField("Дата окончания", blank=True, null=True)
    comment = models.CharField("Комментарий", max_length=255, blank=True)

    class Meta:
        verbose_name = "дополнительная работа"
        verbose_name_plural = "дополнительная работа"

    def __str__(self):
        return "%s — %s" % (self.teacher, self.duty_type)


