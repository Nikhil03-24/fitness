from django.db import models

class Trainee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(default='noemail@example.com')    # photo = models.ImageField(upload_to='trainee_photos/', null=True, blank=True)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Instruction(models.Model):
    trainee = models.ForeignKey(Trainee, on_delete=models.CASCADE, related_name='instructions')
    text = models.TextField()
    date_given = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.trainee.name} - {self.date_given.strftime('%Y-%m-%d')}"
