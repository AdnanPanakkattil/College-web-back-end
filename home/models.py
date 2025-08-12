from django.db import models
from django.db import models
from django.contrib.auth.models import BaseUserManager, User,AbstractBaseUser

# Create your models here.
       
class Courses(models.Model):
    courses_name = models.CharField(max_length=200 ,null=True ,blank=True)


    def __str__(self):
        return self. courses_name
    
class University(models.Model):
    University_name = models.CharField(max_length=200 ,null=True , blank=True)
    image = models.ImageField(upload_to='University/', null=True, blank=True)

class UniversityCourses(models.Model):
    courseid = models.ForeignKey(Courses, on_delete=models.CASCADE, null=True, blank=True)
    University_id = models.ForeignKey(University, on_delete=models.CASCADE, null=True, blank=True)

 
class College(models.Model):
    
    College_name = models.CharField(max_length=200 ,null=True ,blank=True)
    Place = models.CharField(max_length=200 , null=True , blank=True)
    state = models.CharField(max_length=200,null=True , blank=True)
    University_id = models.ForeignKey(University, on_delete=models.CASCADE, null=True, blank=True)
    image = models.ImageField(upload_to='College/', null=True, blank=True)

    def __str__(self):
        return self. College_name


class Contact(models.Model):

    Name = models.CharField(max_length=255,null=True, blank=True)
    Age = models.CharField(max_length=255,null=True,blank=True)
    Phone_number = models.CharField(max_length=255,null=True,blank=True)
    College_name = models.ForeignKey(College, on_delete=models.CASCADE, null=True, blank=True)
    courses_name = models.ForeignKey(Courses, on_delete=models.CASCADE, null=True, blank=True)


# Create your models here.

class UserManager(BaseUserManager):
    def create_user(self,name,email,password=None):
        if not email:
            raise ValueError("Users must have email")
        user = self.model(
            email= self.normalize_email(email),
            name=name,
        )
        user.set_password(password)
        user.save(using=self._db)
        return user
    def create_superuser(self,name,email,password):
        user = self.create_user(
            name=name,
            email=self.normalize_email(email),
            password=password,
        )
        user.is_admin = True  
        user.is_active = True
        user.is_staff = True
        user.is_superuser = True
        
        user.save(using= self._db)
        return user
    
class User(AbstractBaseUser):
    name = models.CharField(max_length=20)
    email = models.EmailField(verbose_name='email address', max_length=40, unique=True)
    date_joined = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True,null=True,blank=True)
    is_staff = models.BooleanField(default=False,null=True,blank=True)
    is_admin = models.BooleanField(default=False,null=True,blank=True)
    is_superuser = models.BooleanField(default=False,null=True,blank=True) 
    
    objects = UserManager()
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['name']
    
    def _str_(self):
        return self.name

    def has_perm(self, perm, obj=None):
        return self.is_admin
    
    def has_module_perms(self, add_label):
        return True