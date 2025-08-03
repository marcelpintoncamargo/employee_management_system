from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

class ProfileModel(models.Model):
    user = models.OneToOneField(User, primary_key=True, related_name='profile' ,on_delete=models.CASCADE)
    # user = models.ForeignKey(User, null=True, blank=True, on_delete=models.CASCADE)
    designation = models.CharField(max_length=30, null=False, blank=False)
    salary = models.IntegerField(null=True, blank=True)  ## I will order by salary, so the fields must be True!
    picture = models.ImageField(upload_to='profiles/', max_length=255, null=True, blank=True)
    phone = models.CharField(max_length=30, null=True, blank=True)
    gender = models.CharField(max_length=10)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ('-salary',)

    def __str__(self):
        return "{0} {1}".format(self.user.first_name, self.user.last_name)

@receiver(post_save, sender=User)
def user_is_created(sender, instance, created, **kwargs):
    if created:
        ProfileModel.objects.create(user=instance)
    else:
        instance.profile.save()