from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils import timezone

class CustomUser(AbstractUser):
    phone = models.CharField(max_length=15, blank=True, null=True)
    deleted_at = models.DateTimeField(null=True, blank=True)
    
    @property
    def is_deleted(self):
        return self.deleted_at is not None
    
    def soft_delete(self):
        """Мягкое удаление пользователя"""
        self.is_active = False
        self.deleted_at = timezone.now()
        self.save()
    
    def restore(self):
        """Восстановление пользователя"""
        self.is_active = True
        self.deleted_at = None
        self.save()
    
    class Meta:
        db_table = 'auth_user'
    
    def __str__(self):
        return self.username