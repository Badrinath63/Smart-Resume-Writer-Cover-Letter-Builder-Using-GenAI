"""Digital_Resume_maker URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from Resume_maker_app import views as r
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('',r.index,name="index"),
    path('about/',r.about,name="about"),
    path('resume/',r.resume,name="resume"),
    path('services/',r.services,name="services"),
    path('skills/',r.skills,name="skills"),
    path('project/',r.project,name="project"),
    path('blog/',r.blog,name="blog"),
    path('contact/',r.contact,name="contact"),
    path('contactpage/',r.contactpage,name="contactpage"),
    path('customer_page/',r.customer_page,name="customer_page"),
    path('customer/',r.customer,name="customer"),
    path('customer_regpage/',r.customer_regpage,name="customer_regpage"),
    path('customer_reg/',r.customer_reg,name="customer_reg"),
    path('customer_login/',r.customer_login,name="customer_login"),
    path('logout/',r.logout,name="logout"),
    path('customer_details_display/',r.customer_details_display,name="customer_details_display"),
    path('customer_password/',r.customer_password,name="customer_password"),
    path('customer_details_edit/<str:email>',r.customer_details_edit,name="customer_details_edit"),
    path('customer_delete/<str:email>',r.customer_delete,name="customer_delete"),
    path('customer_details_update/',r.customer_details_update,name="customer_details_update"),
    path('add_education/',r.add_education,name="add_education"),
    path('add_project/',r.add_project,name="add_project"),
    path('add_skills/',r.add_skills,name="add_skills"),
    path('skill_details/',r.skill_details,name="skill_details"),
    path('education_details/',r.education_details,name="education_details"),
    path('project_details/',r.project_details,name="project_details"),
    path('project_edit/<int:id>',r.project_edit,name="project_edit"),
    path('project_delete/<int:id>',r.project_delete,name="project_delete"),
    path('skill_edit/<int:id>',r.skill_edit,name="skill_edit"),
    path('skill_delete/<int:id>',r.skill_delete,name="skill_delete"),
    path('project_update/',r.project_update,name="project_update"),
    path('skill_update/',r.skill_update,name="skill_update"),
    path('education_edit/<int:id>',r.education_edit,name="education_edit"),
    path('language_edit/<int:id>',r.language_edit,name="language_edit"),
    path('education_delete/<int:id>',r.education_delete,name="education_delete"),
    path('language_delete/<int:id>',r.language_delete,name="language_delete"),
    path('education_update/',r.education_update,name="education_update"),
    path('language_update/',r.language_update,name="language_update"),
    path('add_language/',r.add_language,name="add_language"),
    path('language_details/',r.language_details,name="language_details"),

    path('add_experience/',r.add_experience,name="add_experience"),
    path('experience_details/',r.experience_details,name="experience_details"),
    path('experience_update/',r.experience_update,name="experience_update"),
    path('experience_edit/<int:id>',r.experience_edit,name="experience_edit"),
    path('experience_delete/<int:id>',r.experience_delete,name="experience_delete"),

    path('add_summary/', r.add_summary, name="add_summary"),
    path('add_hobbies/', r.add_hobbies, name="add_hobbies"),

    path('summary_details/', r.summary_details, name="summary_details"),
    path('hobbies_details/', r.hobbies_details, name="hobbies_details"),
    path('add_dec/', r.add_dec, name="add_dec"),
    path('dec_details/', r.dec_details, name="dec_details"),
    path('delete_dec/<int:id>', r.delete_dec, name="delete_dec"),
    path('dec_update/', r.dec_update, name="dec_update"),
    path('dec_edit/<int:id>', r.dec_edit, name="dec_edit"),


    path('summary_update/', r.summary_update, name="summary_update"),
    path('hobbies_update/', r.hobbies_update, name="hobbies_update"),

    path('summary_edit/<int:id>', r.summary_edit, name="summary_edit"),
    path('hobbies_edit/<int:id>', r.hobbies_edit, name="hobbies_edit"),


    path('summary_delete/<int:id>', r.summary_delete, name="summary_delete"),
    path('hobbies_delete/<int:id>', r.hobbies_delete, name="hobbies_delete"),
    path('admin_login/', r.admin_login, name="admin_login"),

    path('admin_home/', r.admin_home, name="admin_home"),
    path('admin_change_password/', r.admin_change_password, name="admin_change_password"),
    path('admin_logout/', r.admin_logout, name="admin_logout"),

    path('view_users/', r.view_users, name="view_users"),
    path('delete_customer/<int:id>', r.delete_customer, name="delete_customer"),
    path('notification/', r.notification, name="notification"),
    path('view_notifications/', r.view_notifications, name="view_notifications"),
    path('delete_notifications/<int:id>', r.delete_notifications, name="delete_notifications"),
    path('customer_view_notifications/', r.customer_view_notifications, name="customer_view_notifications"),
    path('add_achievementss/', r.add_achievementss, name="add_achievementss"),
    path('add_certificationss/', r.add_certificationss, name="add_certificationss"),
    path('achievementss_details/', r.achievementss_details, name="achievementss_details"),
    path('certificationss_details/', r.certificationss_details, name="certificationss_details"),
    path('achievementss_edit/<int:id>',r.achievementss_edit,name="achievementss_edit"),
    path('achievementss_update/',r.achievementss_update,name="achievementss_update"),
    path('achievementss_delete/<int:id>', r.achievementss_delete, name="achievementss_delete"),
    path('certificationss_edit/<int:id>', r.certificationss_edit, name="certificationss_edit"),
    path('certificationss_update/', r.certificationss_update, name="certificationss_update"),
    path('download-resume/', r.download_resume, name='download_resume'),
    path('abcd/', r.abcd, name='abcd'),


    path('add_upload_resumess/', r.add_upload_resumess, name="add_upload_resumess"),
    path('view_upload_resumess/', r.view_upload_resumess, name='view_upload_resumess'),
    path('add_job_notification/', r.add_job_notification, name="add_job_notification"),
    path('view_job_notifications/', r.view_job_notifications, name="view_job_notifications"),




    path('delete_job_notifications/<int:id>', r.delete_job_notifications, name="delete_job_notifications"),
    path('customer_view_job_notifications/', r.customer_view_job_notifications, name="customer_view_job_notifications"),
    path('delete_upload_resumess/<int:id>', r.delete_upload_resumess, name="delete_upload_resumess"),
    path('job_notifications_edit/<int:id>', r.job_notifications_edit, name="job_notifications_edit"),
    path('job_notifications_update/', r.job_notifications_update, name="job_notifications_update"),
    path('add_files/', r.add_files, name="add_files"),
    path('view_add_filess/', r.view_add_filess, name="view_add_filess"),
    path('delete_add_filess/<int:id>', r.delete_add_filess, name="delete_add_filess"),
    path('customer_view_add_filess/', r.customer_view_add_filess, name="customer_view_add_filess"),
    path('certificationss_delete/<int:id>', r.certificationss_delete, name="certificationss_delete"),

    path('accept_customer/<int:id>', r.accept_customer, name="accept_customer"),
    path('reject_customer/<int:id>', r.reject_customer, name="reject_customer"),
    path('resume/templates/', r.resume_templates, name='resume_templates'),
    path('resume/style1/', r.resume_style1, name='resume_style1'),
    path('resume/style2/', r.resume_style2, name='resume_style2'),
    path('resume/style3/', r.resume_style3, name='resume_style3'),

    path('resume/download1/', r.download_resume1, name='download_resume1'),
    path('resume/download2/', r.download_resume2, name='download_resume2'),
    path('resume/download3/', r.download_resume3, name='download_resume3'),
    path('ai-resume/', r.ai_resume, name='ai_resume'),
    path('forgot-password/', r.forgot_password, name='forgot_password'),
    path('send-otp/', r.send_otp, name='send_otp'),
    path('verify-otp/', r.verify_otp, name='verify_otp'),
    path('reset-password/', r.reset_password, name='reset_password'),



]

if settings.DEBUG:
    urlpatterns+=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)



# company name,jobtiotle,category,de,qualification,vacanci,agelimit,ladate toapply,interviewdate,salary,location,skillrequired,experiecnce,workmode,adatetime,responsibilite,role


