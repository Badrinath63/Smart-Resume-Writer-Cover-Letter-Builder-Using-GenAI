from django.db import models

# Create your models here.
class Contact(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField(max_length=100)
    sub=models.CharField(max_length=100)
    msg=models.CharField(max_length=100)

    class Meta:
        db_table="contact_details"


class Customer(models.Model):
    name=models.CharField(max_length=100)
    gender=models.CharField(max_length=100)
    number=models.BigIntegerField()
    city=models.CharField(max_length=100)
    image=models.ImageField(default="No Image")
    desc=models.TextField(max_length=600)
    primary_skill =models.CharField(max_length=200)
    email=models.EmailField(max_length=100)
    role=models.CharField(max_length=100)
    password=models.CharField(max_length=100)
    status = models.CharField(max_length=100, default="On Hold")


    class Meta:
        db_table="customer_details"


class PasswordReset(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    token = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    is_used = models.BooleanField(default=False)

    class Meta:
        db_table = "password_resets"


class Education(models.Model):
    customer=models.ForeignKey(Customer,on_delete=models.CASCADE)
    education=models.CharField(max_length=100)
    stream=models.CharField(max_length=100)
    branch=models.CharField(max_length=100)
    college=models.CharField(max_length=100)
    year=models.BigIntegerField()
    marks=models.CharField(max_length=100)

    class Meta:
        db_table="Education_details"


class Project(models.Model):
    customer=models.ForeignKey(Customer,on_delete=models.CASCADE)
    title=models.CharField(max_length=200)
    description=models.TextField()
    role=models.TextField()
    res=models.TextField()
    client=models.CharField(max_length=200)
    technologies=models.CharField(max_length=300)

    class Meta:
        db_table="project_details"

class Skills(models.Model):
    customer=models.ForeignKey(Customer,on_delete=models.CASCADE)
    skill=models.CharField(max_length=100)
    catagery=models.CharField(max_length=100)
    percentage=models.IntegerField()

    class Meta:
        db_table="skill_details"


class Language(models.Model):
    customer=models.ForeignKey(Customer,on_delete=models.CASCADE)
    language=models.CharField(max_length=100)
    percent=models.IntegerField()

    class Meta:
        db_table="language_details"


class Experience(models.Model):
    customer=models.ForeignKey(Customer,on_delete=models.CASCADE)
    companyname=models.CharField(max_length=100)
    fromyear=models.DateField()
    toyear=models.DateField()
    noyears=models.CharField(max_length=100)
    role=models.CharField(max_length=100)

    class Meta:
        db_table="Experience_details"

class Career(models.Model):
    customer=models.ForeignKey(Customer,on_delete=models.CASCADE)
    summary=models.TextField(max_length=800)

    class Meta:
        db_table="careerobjective_details"

class Hobbies(models.Model):
    customer=models.ForeignKey(Customer,on_delete=models.CASCADE)
    hobbies=models.CharField(max_length=800)

    class Meta:
        db_table="hobbies_details"

class Dec(models.Model):
    customer=models.ForeignKey(Customer,on_delete=models.CASCADE)
    dec=models.CharField(max_length=800)

    class Meta:
        db_table="dec_details"

class Admin(models.Model):
    email = models.EmailField()
    password = models.CharField(max_length=100)

    class Meta:
        db_table = 'Admin'


class Notification(models.Model):
    title = models.CharField(max_length=100)
    description = models.CharField(max_length=100)
    ndatetime = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'Notification'

class Achievements(models.Model):
    customer=models.ForeignKey(Customer,on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    description = models.CharField(max_length=100)
    ayear = models.BigIntegerField()

    class Meta:
        db_table="Achievements"



class Certifications(models.Model):
    customer=models.ForeignKey(Customer,on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    description = models.TextField()
    validfrom = models.BigIntegerField()
    validto = models.BigIntegerField()
    authorized = models.CharField(max_length=100)

    class Meta:
        db_table="Certifications"

class Upload_Resume(models.Model):
    customer=models.ForeignKey(Customer,on_delete=models.CASCADE)
    ufile = models.FileField()

    class Meta:        db_table = 'Upload_Resume'



class Job_Notification(models.Model):
    companyname = models.CharField(max_length=100)
    jobtitle = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    description = models.TextField()
    qualification = models.CharField(max_length=100)
    vacancies = models.CharField(max_length=100)
    agelimit = models.CharField(max_length=100)
    lastdatetoapply = models.DateField(max_length=100)
    interviewdate = models.DateField(max_length=100)
    salary = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    skillsrequired = models.CharField(max_length=100)
    experience = models.CharField(max_length=100)
    workmode = models.CharField(max_length=100)
    responsibilities = models.TextField()
    role = models.CharField(max_length=100)
    application_link=models.URLField()
    primary_skill=models.CharField(max_length=300)
    adatetime = models.DateTimeField(auto_now=True)


    class Meta:
        db_table = 'Job_Notification'

class Add_Files(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    category=models.CharField(max_length=200)
    technology =models.CharField(max_length=300)
    files = models.FileField()
    fdatetime = models.DateTimeField(auto_now=True)


    class Meta:
        db_table = 'Add_Files'
