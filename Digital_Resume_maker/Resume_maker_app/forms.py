from django import forms
from Resume_maker_app.models import Contact,Customer,Education,Project,Skills,Language,Experience,Career,Hobbies,Dec,Notification, Achievements, Certifications,Upload_Resume, Job_Notification, Add_Files

class ContactForms(forms.ModelForm):
    class Meta:
        model=Contact
        fields="__all__"


class CustomerForms(forms.ModelForm):
    class Meta:
        model=Customer
        exclude=['status']


class EducationForms(forms.ModelForm):
    class Meta:
        model=Education
        fields="__all__"


class ProjectForms(forms.ModelForm):
    class Meta:
        model=Project
        fields="__all__"


class SkillForms(forms.ModelForm):
    class Meta:
        model=Skills
        fields="__all__"


class LanguageForms(forms.ModelForm):
    class Meta:
        model=Language
        fields="__all__"


class ExperienceForms(forms.ModelForm):
    class Meta:
        model=Experience
        fields="__all__"



class CareerForms(forms.ModelForm):
    class Meta:
        model=Career
        fields="__all__"


class HobbiesForms(forms.ModelForm):
    class Meta:
        model=Hobbies
        fields="__all__"



class DecForms(forms.ModelForm):
    class Meta:
        model=Dec
        fields="__all__"

class NotificationForm(forms.ModelForm):
    class Meta:
        model = Notification
        fields = ["title", "description"]


class AchievementsForms(forms.ModelForm):
    class Meta:
        model=Achievements
        fields="__all__"


class CertificationsForms(forms.ModelForm):
    class Meta:
        model=Certifications
        fields="__all__"

class Upload_ResumesForms(forms.ModelForm):
    class Meta:
        model=Upload_Resume
        fields="__all__"

class Job_NotificationsForms(forms.ModelForm):
    class Meta:
        model=Job_Notification
        fields="__all__"

class Add_FilesForms(forms.ModelForm):
    class Meta:
        model=Add_Files
        fields="__all__"
