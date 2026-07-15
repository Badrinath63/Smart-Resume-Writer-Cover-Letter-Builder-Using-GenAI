from django.contrib import admin

# Register your models here.


from Resume_maker_app.models import Customer
from Resume_maker_app.models import Contact
from Resume_maker_app.models import Education
from Resume_maker_app.models import Project
from Resume_maker_app.models import Skills
from Resume_maker_app.models import Language
from Resume_maker_app.models import Experience
from Resume_maker_app.models import Career






admin.site.register(Customer)
admin.site.register(Contact)
admin.site.register(Education)
admin.site.register(Project)
admin.site.register(Skills)
admin.site.register(Language)
admin.site.register(Experience)
admin.site.register(Career)