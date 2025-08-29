from django.db import models

class User(models.Model):
    ROLE_CHOICES = [
        ("student", "Student"),
        ("teacher", "Teacher"),
        ("admin", "Admin"),
    ]
    name = models.CharField(max_length=100)
    password_hash = models.CharField(max_length=255)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default="student")
    institution = models.CharField(max_length=150)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.role})"


class StudentDetail(models.Model):
    LEVEL_CHOICES = [
        ("school", "School"),
        ("college", "College"),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="student_detail")
    roll_no = models.CharField(max_length=50)
    level = models.CharField(max_length=10, choices=LEVEL_CHOICES)
    class_name = models.CharField(max_length=50)
    division = models.CharField(max_length=10)

    class Meta:
        unique_together = ("roll_no", "class_name", "division")

    def __str__(self):
        return f"{self.roll_no} - {self.user.name}"


class Video(models.Model):
    section_id = models.IntegerField()
    title = models.CharField(max_length=150)
    description = models.TextField(blank=True, null=True)
    video_data = models.BinaryField()
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class VideoProgress(models.Model):
    STATUS_CHOICES = [
        ("not_started", "Not Started"),
        ("in_progress", "In Progress"),
        ("completed", "Completed"),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="video_progress")
    video = models.ForeignKey(Video, on_delete=models.CASCADE, related_name="progress")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="not_started")
    watched_percentage = models.DecimalField(max_digits=5, decimal_places=2, default=0.00)
    last_watched_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.user.name} - {self.video.title} ({self.status})"
