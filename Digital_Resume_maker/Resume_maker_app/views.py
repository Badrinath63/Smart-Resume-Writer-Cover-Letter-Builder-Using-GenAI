import json
import mimetypes
import random
import string
import urllib
from datetime import timedelta, timezone
from wsgiref.util import FileWrapper
from django.utils import timezone
from django.conf import settings
from django.contrib.auth.hashers import make_password
from django.shortcuts import render,redirect,HttpResponse
from django.template.loader import get_template
from django.views.decorators.http import require_POST
from xhtml2pdf import pisa

from Resume_maker_app.models import Contact,Customer,Education,Project,Skills,Language,Experience,Career,Hobbies,Dec, Admin, Notification, Achievements, Certifications, Upload_Resume, Job_Notification, Add_Files
from Resume_maker_app.forms import ContactForms,CustomerForms,EducationForms,ProjectForms,SkillForms,LanguageForms,ExperienceForms,CareerForms,HobbiesForms,DecForms, NotificationForm, AchievementsForms, CertificationsForms, Upload_ResumesForms, Job_NotificationsForms, Add_FilesForms
from io import BytesIO
import os


# Create your views here.


def index(request):
    return render(request, "index.html", {})


def about(request):
    return render(request, "about.html", {})

def customer_page(request):
    return render(request, "customer_page.html", {})


def resume(request):
    email=request.session['email']
    customers=Customer.objects.filter(email=email)
    project=Project.objects.filter(customer_id=customers[0].id)
    education=Education.objects.filter(customer_id=customers[0].id)
    skill=Skills.objects.filter(customer_id=customers[0].id)
    language=Language.objects.filter(customer_id=customers[0].id)
    experience=Experience.objects.filter(customer_id=customers[0].id)
    summary=Career.objects.filter(customer_id=customers[0].id)
    achievements=Achievements.objects.filter(customer_id=customers[0].id)
    certifications=Certifications.objects.filter(customer_id=customers[0].id)
    hobbies=Hobbies.objects.filter(customer_id=customers[0].id)
    dec=Dec.objects.filter(customer_id=customers[0].id)
    return render(request, "resume.html", {"customers":customers,"projects":project,"educations":education,"skills":skill,"languages":language,"experiences":experience,"summarys":summary,"hobbies":hobbies,"decs":dec,"achievements":achievements,"certifications":certifications })


def resume_templates(request):
    return render(request, "resume_templates.html")


def resume_style1(request):
    email = request.session['email']
    customer = Customer.objects.filter(email=email).first()
    context = {
        "customers": [customer],
        "projects": Project.objects.filter(customer_id=customer.id),
        "educations": Education.objects.filter(customer_id=customer.id),
        "skills": Skills.objects.filter(customer_id=customer.id),
        "languages": Language.objects.filter(customer_id=customer.id),
        "experiences": Experience.objects.filter(customer_id=customer.id),
        "summarys": Career.objects.filter(customer_id=customer.id),
        "achievements": Achievements.objects.filter(customer_id=customer.id),
        "certifications": Certifications.objects.filter(customer_id=customer.id),
        "hobbies": Hobbies.objects.filter(customer_id=customer.id),
        "decs": Dec.objects.filter(customer_id=customer.id),
    }
    return render(request, "resume_style1.html", context)

from collections import defaultdict
from django.shortcuts import render
from .models import Customer, Project, Education, Skills, Language, Experience, Career, Achievements, Certifications, Hobbies, Dec

def resume_style2(request):
    email = request.session['email']
    customer = Customer.objects.filter(email=email).first()

    # Grouping skills by category
    skills_qs = Skills.objects.filter(customer_id=customer.id)
    grouped_skills = defaultdict(list)
    for skill in skills_qs:
        grouped_skills[skill.catagery].append(skill)

    context = {
        "customers": [customer],
        "projects": Project.objects.filter(customer_id=customer.id),
        "educations": Education.objects.filter(customer_id=customer.id),
        "skills": skills_qs,  # keep if needed elsewhere
        "grouped_skills": grouped_skills.items(),  # [(category, [skills])]
        "languages": Language.objects.filter(customer_id=customer.id),
        "experiences": Experience.objects.filter(customer_id=customer.id),
        "summarys": Career.objects.filter(customer_id=customer.id),
        "achievements": Achievements.objects.filter(customer_id=customer.id),
        "certifications": Certifications.objects.filter(customer_id=customer.id),
        "hobbies": Hobbies.objects.filter(customer_id=customer.id),
        "decs": Dec.objects.filter(customer_id=customer.id),
    }
    return render(request, "resume_style2.html", context)


def resume_style3(request):
    email = request.session['email']
    customer = Customer.objects.filter(email=email).first()
    context = {
        "customers": [customer],
        "projects": Project.objects.filter(customer_id=customer.id),
        "educations": Education.objects.filter(customer_id=customer.id),
        "skills": Skills.objects.filter(customer_id=customer.id),
        "languages": Language.objects.filter(customer_id=customer.id),
        "experiences": Experience.objects.filter(customer_id=customer.id),
        "summarys": Career.objects.filter(customer_id=customer.id),
        "achievements": Achievements.objects.filter(customer_id=customer.id),
        "certifications": Certifications.objects.filter(customer_id=customer.id),
        "hobbies": Hobbies.objects.filter(customer_id=customer.id),
        "decs": Dec.objects.filter(customer_id=customer.id),
    }
    return render(request, "resume_style3.html", context)


def services(request):
    return render(request, "services.html", {})



def skills(request):
    return render(request, "skills.html", {})


def project(request):
    return render(request, "projects.html", {})


def blog(request):
    return render(request, "blog.html", {})


def contact(request):
    return render(request, "contact.html", {})





def contact(request):
    if request.method == "POST":
        contact = ContactForms(request.POST)
        if contact.is_valid():
            contact.save()
            # ✅ Redirect with GET param after successful post
            return redirect("/contact?submitted=true")

    # ✅ Check if redirected with submitted param
    submitted = request.GET.get("submitted")
    msg = "Thanks For Contacting Us" if submitted == "true" else ""

    return render(request, "contact.html", {"msg": msg})



def contactpage(request):
    if request.method == "POST":
        contact = ContactForms(request.POST)
        if contact.is_valid():
            contact.save()
            # ✅ Redirect with GET param after successful post
            return redirect("/contact?submitted=true")

    # ✅ Check if redirected with submitted param
    submitted = request.GET.get("submitted")
    msg = "Thanks For Contacting Us" if submitted == "true" else ""

    return render(request, "contact.html", {"msg": msg})



def customer_regpage(request):
    return render(request,"customer_reg.html",{})


def customer_reg(request):
    print("register")
    if request.method == "POST":
        print("posted")
        register = CustomerForms(request.POST, request.FILES)
        print(register.errors)
        validation = request.POST["email"]
        obj1 = Customer.objects.filter(email=validation).exists()
        obj2 = Admin.objects.filter(email=validation).exists()

        if not obj1 and not obj2:
            if register.is_valid():
                print("is valid")
                customer = register.save()

                # Send email with HTML content directly in views
                try:
                    subject = "Welcome to Digital Resume Maker"

                    # HTML email content with inline styles
                    html_message = f"""
                    <!DOCTYPE html>
                    <html>
                    <head>
                        <meta charset="UTF-8">
                        <title>Welcome to Digital Resume Maker</title>
                    </head>
                    <body>
                        <div style="font-family: Arial, sans-serif; line-height: 1.6; color: #333; max-width: 600px; margin: 0 auto; padding: 20px;">
                            <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 30px; text-align: center; border-radius: 10px 10px 0 0;">
                                <h1 style="margin: 0; font-size: 24px;">🎯 Digital Resume Maker</h1>
                                <p style="margin-top: 10px;">Your Professional Resume Journey Begins Here!</p>
                            </div>

                            <div style="background: #f9f9f9; padding: 30px; border: 1px solid #ddd; border-top: none; border-radius: 0 0 10px 10px;">
                                <h2 style="color: #667eea;">Welcome, {customer.name}! 👋</h2>

                                <p>Thank you for registering with <strong style="color: #667eea;">Digital Resume Maker</strong>! We're excited to have you on board.</p>

                                <p>With our platform, you can:</p>
                                <ul style="padding-left: 20px;">
                                    <li style="margin-bottom: 8px;">✨ Create professional, eye-catching resumes</li>
                                    <li style="margin-bottom: 8px;">📱 Choose from multiple modern templates</li>
                                    <li style="margin-bottom: 8px;">💼 Showcase your skills and experience effectively</li>
                                    <li style="margin-bottom: 8px;">📊 Track your resume performance</li>
                                    <li style="margin-bottom: 8px;">🎨 Customize designs to match your personality</li>
                                </ul>

                                <p>Your registered email: <strong style="color: #667eea;">{customer.email}</strong></p>

                                <p>Get started now by logging into your account and creating your first professional resume!</p>

                                <p>Need help? Our support team is here for you 24/7. Feel free to reach out anytime!</p>

                                <p>Best regards,<br>
                                <strong>The Digital Resume Maker Team</strong></p>
                            </div>

                            <div style="text-align: center; margin-top: 30px; font-size: 12px; color: #999;">
                                <p>© Digital Resume Maker. All rights reserved.</p>
                                <p>This is an automated message, please do not reply to this email.</p>
                            </div>
                        </div>
                    </body>
                    </html>
                    """

                    # Plain text version as fallback
                    plain_message = f"""
                    Welcome to Digital Resume Maker!

                    Thank you for registering with Digital Resume Maker! We're excited to have you on board.

                    With our platform, you can:
                    - Create professional, eye-catching resumes
                    - Choose from multiple modern templates
                    - Showcase your skills and experience effectively
                    - Track your resume performance
                    - Customize designs to match your personality

                    Your registered email: {customer.email}

                    Get started now by logging into your account and creating your first professional resume!

                    Need help? Our support team is here for you 24/7.

                    Best regards,
                    The Digital Resume Maker Team

                    © Digital Resume Maker. All rights reserved.
                    """

                    from_email = settings.EMAIL_HOST_USER
                    to_email = [customer.email]

                    send_mail(
                        subject,
                        plain_message,
                        from_email,
                        to_email,
                        html_message=html_message,
                        fail_silently=False,
                    )

                    return render(request, "customer.html", {
                        "msg": "Your Details Are Registered Successfully! Welcome email has been sent to your email address."
                    })

                except Exception as e:
                    print(f"Email sending failed: {e}")
                    return render(request, "customer.html", {
                        "msg": "Your Details Are Registered Successfully! (But welcome email could not be sent)"
                    })

            return render(request, 'customer_reg.html', {"msg": "Not Registered"})
        else:
            return render(request, 'customer_reg.html', {"msg": "This Email is Already Exists"})

    return render(request, 'customer_reg.html', {})



def customer(request):
    return render(request, "customer.html", {})


from django.contrib import messages
from django.shortcuts import render, redirect

def customer_login(request):
    if request.method == "POST":
        email = request.POST["email"]
        password = request.POST["password"]
        login = Customer.objects.filter(email=email, password=password)

        if login.exists():
            if login[0].status == "Accepted":
                request.session['email'] = email
                client = Customer.objects.get(email=email)

                return render(request, "customer_page.html", {})
            else:
                messages.warning(request, "Your Account Is On Hold!")
                return redirect("customer_login")
        else:
            messages.error(request, "Invalid Email or Password")
            return redirect("customer_login")

    return render(request, "customer.html")



def logout(request):
    request.session["email"] = ""
    del request.session["email"]
    return render(request, "customer.html", {})


def forgot_password(request):
    """View for forgot password page"""
    return render(request, 'forgot_password.html')


def send_otp(request):
    """Send OTP to customer's email"""
    if request.method == "POST":
        email = request.POST.get("email")

        try:
            customer = Customer.objects.get(email=email)

            # Generate 6-digit OTP
            otp = ''.join(random.choices(string.digits, k=6))

            # Save OTP in session
            request.session['reset_otp'] = otp
            request.session['reset_email'] = email
            request.session['otp_created_at'] = timezone.now().isoformat()

            # Send OTP via email
            subject = "Password Reset OTP - Digital Resume Maker"

            html_message = f"""
            <!DOCTYPE html>
            <html>
            <head>
                <meta charset="UTF-8">
                <title>Password Reset OTP</title>
            </head>
            <body>
                <div style="font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto; padding: 20px;">
                    <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 30px; text-align: center; border-radius: 10px 10px 0 0;">
                        <h1 style="margin: 0;">🔐 Digital Resume Maker</h1>
                        <p style="margin-top: 10px;">Password Reset Request</p>
                    </div>

                    <div style="background: #f9f9f9; padding: 30px; border: 1px solid #ddd; border-top: none; border-radius: 0 0 10px 10px;">
                        <h2 style="color: #667eea;">Hello {customer.name}!</h2>

                        <p>We received a request to reset your password for your Digital Resume Maker account.</p>

                        <p>Your OTP for password reset is:</p>

                        <div style="text-align: center; margin: 30px 0;">
                            <div style="font-size: 32px; font-weight: bold; color: #667eea; letter-spacing: 5px; padding: 15px; background: white; border-radius: 10px; display: inline-block;">
                                {otp}
                            </div>
                        </div>

                        <p>This OTP is valid for <strong>10 minutes</strong>.</p>

                        <p>If you didn't request this password reset, please ignore this email or contact support.</p>

                        <p>Best regards,<br>
                        <strong>Digital Resume Maker Team</strong></p>
                    </div>

                    <div style="text-align: center; margin-top: 30px; font-size: 12px; color: #999;">
                        <p>© Digital Resume Maker. All rights reserved.</p>
                    </div>
                </div>
            </body>
            </html>
            """

            plain_message = f"""
            Password Reset OTP - Digital Resume Maker

            Hello {customer.name}!

            We received a request to reset your password.

            Your OTP for password reset is: {otp}

            This OTP is valid for 10 minutes.

            If you didn't request this password reset, please ignore this email.

            Best regards,
            Digital Resume Maker Team
            """

            send_mail(
                subject,
                plain_message,
                settings.EMAIL_HOST_USER,
                [email],
                html_message=html_message,
                fail_silently=False,
            )

            return render(request, 'verify_otp.html', {
                "msg": "OTP has been sent to your email address!",
                "email": email
            })

        except Customer.DoesNotExist:
            return render(request, 'forgot_password.html', {
                "msg": "No account found with this email address!"
            })
        except Exception as e:
            print(f"Error sending OTP: {e}")
            return render(request, 'forgot_password.html', {
                "msg": "Error sending OTP. Please try again later."
            })

    return redirect('forgot_password')


def verify_otp(request):
    """Verify OTP entered by user"""
    if request.method == "POST":
        entered_otp = request.POST.get("otp")
        email = request.POST.get("email")

        stored_otp = request.session.get('reset_otp')
        stored_email = request.session.get('reset_email')
        otp_created_at = request.session.get('otp_created_at')

        # Check if OTP exists in session
        if not stored_otp or not stored_email:
            return render(request, 'forgot_password.html', {
                "msg": "Session expired. Please request OTP again."
            })

        # Check if email matches
        if email != stored_email:
            return render(request, 'verify_otp.html', {
                "msg": "Email mismatch!",
                "email": email
            })

        # Check if OTP is valid (10 minutes)
        if otp_created_at:
            created_time = timezone.datetime.fromisoformat(otp_created_at)
            current_time = timezone.now()
            time_diff = current_time - created_time

            if time_diff > timedelta(minutes=10):
                # Clear session
                del request.session['reset_otp']
                del request.session['reset_email']
                del request.session['otp_created_at']
                return render(request, 'forgot_password.html', {
                    "msg": "OTP has expired. Please request a new OTP."
                })

        # Verify OTP
        if entered_otp == stored_otp:
            return render(request, 'reset_password.html', {
                "email": email,
                "msg": "OTP verified! Please set your new password."
            })
        else:
            return render(request, 'verify_otp.html', {
                "msg": "Invalid OTP! Please try again.",
                "email": email
            })

    return redirect('forgot_password')


def reset_password(request):
    """Reset password after OTP verification"""
    if request.method == "POST":
        email = request.POST.get("email")
        new_password = request.POST.get("new_password")
        confirm_password = request.POST.get("confirm_password")

        # Check if passwords match
        if new_password != confirm_password:
            return render(request, 'reset_password.html', {
                "msg": "Passwords do not match!",
                "email": email
            })

        # Check password length
        if len(new_password) < 6:
            return render(request, 'reset_password.html', {
                "msg": "Password must be at least 6 characters long!",
                "email": email
            })

        try:
            # Update customer password
            customer = Customer.objects.get(email=email)
            customer.password = new_password # Hash the password
            customer.save()

            # Clear session
            if 'reset_otp' in request.session:
                del request.session['reset_otp']
            if 'reset_email' in request.session:
                del request.session['reset_email']
            if 'otp_created_at' in request.session:
                del request.session['otp_created_at']

            # Send confirmation email
            subject = "Password Changed Successfully - Digital Resume Maker"

            html_message = f"""
            <!DOCTYPE html>
            <html>
            <head>
                <meta charset="UTF-8">
                <title>Password Changed</title>
            </head>
            <body>
                <div style="font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto; padding: 20px;">
                    <div style="background: #4CAF50; color: white; padding: 30px; text-align: center; border-radius: 10px 10px 0 0;">
                        <h1 style="margin: 0;">✅ Password Changed!</h1>
                    </div>

                    <div style="background: #f9f9f9; padding: 30px; border: 1px solid #ddd; border-top: none; border-radius: 0 0 10px 10px;">
                        <h2 style="color: #4CAF50;">Hello {customer.name}!</h2>

                        <p>Your password has been successfully changed.</p>

                        <p>If you did not perform this action, please contact our support team immediately.</p>

                        <p>You can now login with your new password.</p>

                        <p>Best regards,<br>
                        <strong>Digital Resume Maker Team</strong></p>
                    </div>
                </div>
            </body>
            </html>
            """

            plain_message = f"""
            Password Changed Successfully

            Hello {customer.name}!

            Your password has been successfully changed.

            If you did not perform this action, please contact our support team immediately.

            You can now login with your new password.

            Best regards,
            Digital Resume Maker Team
            """

            send_mail(
                subject,
                plain_message,
                settings.EMAIL_HOST_USER,
                [email],
                html_message=html_message,
                fail_silently=False,
            )

            return render(request, 'customer.html', {
                "msg": "Password reset successful! Please login with your new password."
            })

        except Customer.DoesNotExist:
            return render(request, 'forgot_password.html', {
                "msg": "Account not found!"
            })

    return redirect('forgot_password')


def customer_details_display(request):
    email = request.session['email']
    customer = Customer.objects.get(email=email)
    return render(request, "customer_details.html", {"customer": customer})


def is_customer(request):
    if request.session.__contains__("email"):
        return True
    else:
        return False




def customer_password(request):
        email = request.session["email"]

        if is_customer(request):
            if request.method == "POST":
                password = request.POST["password"]
                print('******************', password)
                newpassword = request.POST["newpassword"]
                print('****************', newpassword)

                # Check if the new password is the same as the current password
                if password == newpassword:
                    msg = "New Password Cannot Be Same As the Current Password."
                    return render(request, "customer_password.html", {"msg": msg, "email": email})

                try:
                    # Fetch the customer by email and password (current password)
                    cust = Customer.objects.get(email=email, password=password)

                    # Update the password
                    cust.password = newpassword
                    cust.save()
                    msg = "Password Updated Successfully"
                    return render(request, "customer.html", {"msg": msg, "email": email})

                except Customer.DoesNotExist:
                    # Handle the case where the credentials are invalid
                    msg = "Invalid Current Password. Please Try Again."
                    return render(request, "customer_password.html", {"msg": msg, "email": email})

            return render(request, "customer_password.html", {"email": email})

        else:
            return render(request, "customer_password.html", {"email": email})




def customer_details_edit(request, email):
    user = Customer.objects.get(email=email)
    return render(request, "edit.html", {"customer": user})


def customer_details_update(request):
    if request.method == "POST":
        print("error:")
        email = request.POST["email"]
        print("hello")
        users = Customer.objects.get(email=email)
        users = CustomerForms(request.POST,request.FILES ,instance=users)
        print("error:", users.errors)
        if users.is_valid():
            print("error:", users.errors)
            users.save()
        return redirect("/customer_details_display")
    return redirect("/customer_details_display")


def customer_delete(request, email):
    user = Customer.objects.get(email=email)
    user.delete()
    return redirect("/customer_regpage")




def add_education(request):
    email = request.session.get('email')
    customer = Customer.objects.get(email=email)
    msg = ""
    color = "red"  # Default to red for errors

    if request.method == "POST":
        education_form = EducationForms(request.POST)
        education_value = request.POST.get('education')

        # Check for duplicate entry
        if Education.objects.filter(customer=customer, education=education_value).exists():
            msg = "❌ This education already exists!"
            return render(request, "add_education.html", {
                "id": customer.id,
                "education": education_form,
                "msg": msg,
                "msg_color": color
            })

        if education_form.is_valid():
            new_education = education_form.save(commit=False)
            new_education.customer = customer
            new_education.save()
            # Redirect to education_details on success
            return redirect("/education_details")
        else:
            msg = "❌ Please correct the form errors."

    else:
        education_form = EducationForms()

    return render(request, "add_education.html", {
        "id": customer.id,
        "education": education_form,
        "msg": msg,
        "msg_color": color
    })



def add_hobbies(request):
    email = request.session.get('email')
    customer = Customer.objects.get(email=email)
    msg = ""
    msg_color = "red"  # Default to red for errors

    if request.method == "POST":
        form = HobbiesForms(request.POST)
        hobbies_value = request.POST.get('hobbies')

        # Check if the same hobby already exists for this customer
        if Hobbies.objects.filter(customer=customer, hobbies=hobbies_value).exists():
            msg = "❌ This hobby already exists!"
            return render(request, "add_hobbies.html", {
                "id": customer.id,
                "form": form,
                "msg": msg,
                "msg_color": msg_color
            })

        if form.is_valid():
            new_hobby = form.save(commit=False)
            new_hobby.customer = customer
            new_hobby.save()
            # Redirect on successful save
            return redirect("/hobbies_details")
        else:
            msg = "❌ Please correct the form errors."

    else:
        form = HobbiesForms()

    return render(request, "add_hobbies.html", {
        "id": customer.id,
        "form": form,
        "msg": msg,
        "msg_color": msg_color
    })


def hobbies_details(request):
    email = request.session['email']
    customer = Customer.objects.get(email=email)
    education = Hobbies.objects.filter(customer_id=customer.id)
    print("hii")
    return render(request, "hobbies_details.html", {"hobbies": education})




def education_details(request):
    email = request.session['email']
    customer = Customer.objects.get(email=email)
    education = Education.objects.filter(customer_id=customer.id)
    print("hii")
    return render(request, "Education_details.html", {"educations": education})





def add_project(request):
    email = request.session.get('email')
    customer = Customer.objects.get(email=email)
    msg = ""
    msg_color = "red"  # Default to red for errors

    if request.method == "POST":
        project = ProjectForms(request.POST)

        if project.is_valid():
            title = project.cleaned_data['title']
            existing = Project.objects.filter(title=title, customer=customer).exists()

            if existing:
                msg = "⚠️ A project with this title already exists."
            else:
                instance = project.save(commit=False)
                instance.customer = customer
                instance.save()
                return redirect("/project_details")
        else:
            msg = "❌ Please correct the errors in the form."
    else:
        project = ProjectForms()

    return render(request, "add_project.html", {
        "id": customer.id,
        "form": project,
        "msg": msg,
        "msg_color": msg_color
    })



def project_details(request):
    email = request.session['email']
    customer = Customer.objects.get(email=email)
    project_queryset = Project.objects.filter(customer_id=customer.id)

    # Create a new list with technology lists pre-split
    projects = []
    for proj in project_queryset:
        proj.technologies_list = [tech.strip() for tech in proj.technologies.split(',')] if proj.technologies else []
        projects.append(proj)

    return render(request, "project_details.html", {"projects": projects})




def education_edit(request, id):
    education = Education.objects.get(id=id)
    return render(request, "education_edit.html", {"education": education})


def education_update(request):
    global id
    email = request.session['email']
    customer = Customer.objects.get(email=email)
    if request.method == "POST":
        id = request.POST["id"]
        education = Education.objects.get(id=id)
        education = EducationForms(request.POST, instance=education)
        print('hi')
        print(education.errors)
        if education.is_valid():
            print(education.errors)
            education.save()
            education = Education.objects.filter(customer_id=customer.id)
            return redirect("/education_details")
    return render(request, "customer_page.html", {"id": id})

def hobbies_edit(request, id):
    education = Hobbies.objects.get(id=id)
    return render(request, "hobbies_edit.html", {"hobbie": education})


def hobbies_update(request):
    global id
    email = request.session['email']
    customer = Customer.objects.get(email=email)
    if request.method == "POST":
        id = request.POST["id"]
        education = Hobbies.objects.get(id=id)
        education = HobbiesForms(request.POST, instance=education)
        print('hi')
        print(education.errors)
        if education.is_valid():
            print(education.errors)
            education.save()
            education = Hobbies.objects.filter(customer_id=customer.id)
            return redirect("/hobbies_details")
    return render(request, "customer_page.html", {"id": id})


def project_edit(request, id):
    project = Project.objects.get(id=id)
    return render(request, "project_edi.html", {"project": project})


def project_update(request):
    global id
    email = request.session['email']
    customer = Customer.objects.get(email=email)
    if request.method == "POST":
        id = request.POST["id"]
        project = Project.objects.get(id=id)
        project = ProjectForms(request.POST ,instance=project)
        print('hi')
        print(project.errors)
        if project.is_valid():
            print(project.errors)
            project.save()
            project = Project.objects.filter(customer_id=customer.id)
            return redirect("/project_details")
    return render(request, "customer_page.html", {"id": id})


def education_delete(request, id):
    education= Education.objects.get(id=id)
    education.delete()
    return redirect("/add_education")


def hobbies_delete(request, id):
    education= Hobbies.objects.get(id=id)
    education.delete()
    return redirect("/add_hobbies")

def project_delete(request, id):
    project= Project.objects.get(id=id)
    project.delete()
    return redirect("/add_project")




def add_skills(request):
    email = request.session.get('email')
    customer = Customer.objects.get(email=email)
    msg = ""
    msg_color = "red"  # Default to red for errors

    if request.method == "POST":
        form = SkillForms(request.POST)
        skill_value = request.POST.get('skill')

        # Check if this skill already exists for the current customer
        if Skills.objects.filter(customer=customer, skill=skill_value).exists():
            msg = "❌ This skill already exists!"
            return render(request, "add_skills.html", {
                "id": customer.id,
                "form": form,
                "msg": msg,
                "msg_color": msg_color
            })

        if form.is_valid():
            new_skill = form.save(commit=False)
            new_skill.customer = customer
            new_skill.save()
            return redirect("/skill_details")
        else:
            msg = "❌ Please correct the form errors."

    else:
        form = SkillForms()

    return render(request, "add_skills.html", {
        "id": customer.id,
        "form": form,
        "msg": msg,
        "msg_color": msg_color
    })


def skill_details(request):
    email = request.session['email']
    customer = Customer.objects.get(email=email)
    skills = Skills.objects.filter(customer_id=customer.id)
    print("hii")
    return render(request, "skills_details.html", {"skills": skills})


def skill_edit(request, id):
    skills = Skills.objects.get(id=id)
    return render(request, "skill_edit.html", {"skill": skills})

def skill_update(request):
    global id
    email = request.session['email']
    customer = Customer.objects.get(email=email)
    if request.method == "POST":
        id = request.POST["id"]
        skills = Skills.objects.get(id=id)
        skills = SkillForms(request.POST, instance=skills)
        print('hi')
        print(skills.errors)
        if skills.is_valid():
            print(skills.errors)
            skills.save()
            skills = Skills.objects.filter(customer_id=customer.id)
            return redirect("/skill_details")
    return render(request, "customer_page.html", {"id": id})


def skill_delete(request, id):
    skills= Skills.objects.get(id=id)
    skills.delete()
    return redirect("/add_skills")




def add_language(request):
    email = request.session.get('email')
    customer = Customer.objects.get(email=email)
    msg = ""
    msg_color = "red"  # Default to red for errors

    if request.method == "POST":
        form = LanguageForms(request.POST)
        language_value = request.POST.get('language')

        # Check if the language already exists for this customer
        if Language.objects.filter(customer=customer, language=language_value).exists():
            msg = "❌ This language already exists!"
            return render(request, "add_language.html", {
                "id": customer.id,
                "form": form,
                "msg": msg,
                "msg_color": msg_color
            })

        if form.is_valid():
            new_lang = form.save(commit=False)
            new_lang.customer = customer
            new_lang.save()
            return redirect("/language_details")
        else:
            msg = "❌ Please correct the form errors."

    else:
        form = LanguageForms()

    return render(request, "add_language.html", {
        "id": customer.id,
        "form": form,
        "msg": msg,
        "msg_color": msg_color
    })


def language_details(request):
    email = request.session['email']
    customer = Customer.objects.get(email=email)
    language = Language.objects.filter(customer_id=customer.id)
    print("hii")
    return render(request, "language_details.html", {"languages": language})


def language_edit(request, id):
    languages = Language.objects.get(id=id)
    return render(request, "language_edit.html", {"language": languages})

def language_update(request):
    global id
    email = request.session['email']
    customer = Customer.objects.get(email=email)
    if request.method == "POST":
        id = request.POST["id"]
        language = Language.objects.get(id=id)
        language = LanguageForms(request.POST, instance=language)
        print('hi')
        print(language.errors)
        if language.is_valid():
            print(language.errors)
            language.save()
            languages = Language.objects.filter(customer_id=customer.id)
            return redirect("/language_details")
    return render(request, "language_details.html", {"id": id})


def language_delete(request, id):
    language= Language.objects.get(id=id)
    language.delete()
    return redirect("/add_language")



def add_experience(request):
    email = request.session.get('email')
    customer = Customer.objects.get(email=email)
    msg = ""
    msg_color = "red"  # Default to error color

    if request.method == "POST":
        form = ExperienceForms(request.POST)
        companyname = request.POST.get('companyname')

        # Check if the company name already exists for this customer
        if Experience.objects.filter(customer=customer, companyname=companyname).exists():
            msg = "❌ This company experience already exists!"
            return render(request, "add_experience.html", {
                "id": customer.id,
                "form": form,
                "msg": msg,
                "msg_color": msg_color
            })

        if form.is_valid():
            new_exp = form.save(commit=False)
            new_exp.customer = customer
            new_exp.save()
            return redirect("/experience_details")
        else:
            msg = "❌ Please correct the form errors."

    else:
        form = ExperienceForms()

    return render(request, "add_experience.html", {
        "id": customer.id,
        "form": form,
        "msg": msg,
        "msg_color": msg_color
    })



def experience_details(request):
    email = request.session['email']
    customer = Customer.objects.get(email=email)
    experience = Experience.objects.filter(customer_id=customer.id)
    print("hii")
    return render(request, "experience_details.html", {"experiences": experience})


def experience_edit(request, id):
    experience = Experience.objects.get(id=id)
    return render(request, "experience_edit.html", {"experience": experience})


def experience_update(request):
    global id
    email = request.session['email']
    customer = Customer.objects.get(email=email)
    if request.method == "POST":
        id = request.POST["id"]
        experience = Experience.objects.get(id=id)
        experience = ExperienceForms(request.POST, instance=experience)
        print('hi')
        print(experience.errors)
        if experience.is_valid():
            print(experience.errors)
            experience.save()
            experience = Experience.objects.filter(customer_id=customer.id)
            return redirect("/experience_details")
    return render(request, "experience_details.html", {"id": id})


def experience_delete(request, id):
    experience= Experience.objects.get(id=id)
    experience.delete()
    return redirect("/experience_details")



def add_summary(request):
    email = request.session['email']
    customer = Customer.objects.get(email=email)
    if request.method == "POST":
        summary = CareerForms(request.POST)
        print('hi')
        print("skills",summary.errors)
        if summary.is_valid():
            print(summary.errors)
            summary.save()
            return redirect("/summary_details")
    return render(request, "add_profilesummary.html", {"id": customer.id})


def summary_details(request):
    email = request.session['email']
    customer = Customer.objects.get(email=email)
    summary = Career.objects.filter(customer_id=customer.id)
    print("hii")
    return render(request, "summary_details.html", {"summarys": summary})


def summary_edit(request, id):
    summary = Career.objects.get(id=id)
    return render(request, "summary_edit.html", {"summary": summary})


def summary_update(request):
    global id
    email = request.session['email']
    customer = Customer.objects.get(email=email)
    if request.method == "POST":
        id = request.POST["id"]
        summary = Career.objects.get(id=id)
        summary = CareerForms(request.POST, instance=summary)
        print('hi')
        print(summary.errors)
        if summary.is_valid():
            print(summary.errors)
            summary.save()
            summary = Career.objects.filter(customer_id=customer.id)
            return redirect("/summary_details")
    return render(request, "customer_page.html", {"id": id})


def summary_delete(request, id):
    experience= Career.objects.get(id=id)
    experience.delete()
    return redirect("/add_summary")


def add_dec(request):
    email = request.session['email']
    customer = Customer.objects.get(email=email)

    # Check if already has a declaration
    if Dec.objects.filter(customer_id=customer.id).exists():
        return redirect('dec_details')  # or show message

    if request.method == "POST":
        form = DecForms(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dec_details')  # success redirect
    return render(request, "add_dec.html", {"id": customer.id})




def dec_details(request):
    email = request.session['email']
    customer = Customer.objects.get(email=email)
    declarations = Dec.objects.filter(customer_id=customer.id)
    has_dec = declarations.exists()

    return render(request, "dec_details.html", {
        "decs": declarations,
        "show_add": not has_dec  # Show the add button only if no declarations
    })





def delete_dec(request, id):
    users = Dec.objects.get(id=id)
    users.delete()
    return redirect("/dec_details")

def dec_edit(request, id):
    dec = Dec.objects.get(id=id)
    return render(request, "dec_edit.html", {"dec": dec})


def dec_update(request):
    global id
    email = request.session['email']
    customer = Customer.objects.get(email=email)
    if request.method == "POST":
        id = request.POST["id"]
        summary = Dec.objects.get(id=id)
        summary = DecForms(request.POST, instance=summary)
        print('hi')
        print(summary.errors)
        if summary.is_valid():
            print(summary.errors)
            summary.save()
            summary = Dec.objects.filter(customer_id=customer.id)
            return redirect("/dec_details")
    return render(request, "dec_details.html", {"id": id})


from django.contrib import messages
from django.shortcuts import render, redirect
from .models import Admin  # adjust if needed

def admin_login(request):
    if request.method == "POST":
        email = request.POST['email']
        password = request.POST['password']
        print(email, password)

        admin = Admin.objects.filter(email=email, password=password)

        if admin.exists():
            print("hello")
            request.session["email"] = email
            return render(request, "admin_home.html", {})
        else:
            messages.error(request, "Invalid Email or Password")
            return redirect("admin_login")  # make sure 'admin_login' is the correct URL name

    return render(request, "admin_login.html")


def admin_home(request):
    return render(request, "admin_home.html", {})

def admin_is_login(request):
    if request.session.__contains__("email"):
        return True
    else:
        return False


def admin_change_password(request):
        email = request.session["email"]

        if admin_is_login(request):
            if request.method == "POST":
                password = request.POST["password"]
                print('******************', password)
                newpassword = request.POST["newpassword"]
                print('****************', newpassword)

                # Check if the new password is the same as the current password
                if password == newpassword:
                    msg = "New Password Cannot Be Same As the Current Password."
                    return render(request, "admin_change_password.html", {"msg": msg, "email": email})

                try:
                    # Fetch the customer by email and password (current password)
                    cust = Admin.objects.get(email=email, password=password)

                    # Update the password
                    cust.password = newpassword
                    cust.save()
                    msg = "Password Updated Successfully"
                    return render(request, "admin_login.html", {"msg": msg, "email": email})

                except Admin.DoesNotExist:
                    # Handle the case where the credentials are invalid
                    msg = "Invalid Current Password. Please Try Again."
                    return render(request, "admin_change_password.html", {"msg": msg, "email": email})

            return render(request, "admin_change_password.html", {"email": email})

        else:
            return render(request, "admin_change_password.html", {"email": email})


def admin_logout(request):
    return redirect("/admin_login")

def view_users(request):
    users = Customer.objects.all()
    return render(request, "view_users.html", {"users": users})

def delete_customer(request, id):
    users = Customer.objects.get(id=id)
    users.delete()
    return redirect("/view_users")


def notification(request):
    if request.method == "POST":
        print("hii")
        form = NotificationForm(request.POST)
        print("hii")
        if form.is_valid():
            form.save()
        return redirect("/view_notifications")
    return render(request, "notification.html", {})

def view_notifications(request):
    notifications = Notification.objects.all()
    return render(request, "view_notifications.html", {"notifications": notifications})

def delete_notifications(request, id):
    notifications = Notification.objects.get(id=id)
    notifications.delete()
    return redirect("/view_notifications")

def customer_view_notifications(request):
    notifications = Notification.objects.all()
    return render(request, "customer_view_notifications.html", {"notifications": notifications})


def add_achievementss(request):
    email = request.session.get('email')
    customer = Customer.objects.get(email=email)
    msg = ""
    msg_color = "red"  # Default to error color

    if request.method == "POST":
        form = AchievementsForms(request.POST)
        title = request.POST.get('title')

        # Check if the title already exists for this customer
        if Achievements.objects.filter(customer=customer, title=title).exists():
            msg = "❌ This achievement title already exists!"
        elif form.is_valid():
            new_achieve = form.save(commit=False)
            new_achieve.customer = customer
            new_achieve.save()
            msg = "✅ Achievement added successfully!"
            msg_color = "green"
            return redirect("achievementss_details")  # Use name from your `urls.py`
        else:
            msg = "❌ Please correct the form errors."

    else:
        form = AchievementsForms()

    return render(request, "add_achievementss.html", {
        "form": form,
        "id": customer.id,
        "msg": msg,
        "msg_color": msg_color
    })




def add_certificationss(request):
    email = request.session.get('email')
    customer = Customer.objects.get(email=email)
    form = CertificationsForms()
    msg = ""
    msg_color = "red"

    if request.method == "POST":
        form = CertificationsForms(request.POST)
        title = request.POST.get('title')

        # Check for duplicate title
        if Certifications.objects.filter(customer=customer, title=title).exists():
            msg = "❌ This certification title already exists!"
        elif form.is_valid():
            new_cert = form.save(commit=False)
            new_cert.customer = customer
            new_cert.save()
            msg = "✅ Certification added successfully!"
            msg_color = "green"
            return redirect("certificationss_details")  # Only redirect if success
        else:
            msg = "❌ Please correct the form errors."

    return render(request, "add_certificationss.html", {
        "form": form,
        "id": customer.id,
        "msg": msg,
        "msg_color": msg_color
    })


def achievementss_details(request):
    email = request.session['email']
    customer = Customer.objects.get(email=email)
    achievementss = Achievements.objects.filter(customer_id=customer.id)
    print("hii")
    return render(request, "achievementss_details.html", {"achievementss": achievementss})


def certificationss_details(request):
    email = request.session['email']
    customer = Customer.objects.get(email=email)
    certificationss = Certifications.objects.filter(customer_id=customer.id)
    print("hii")
    return render(request, "certificationss_details.html", {"certificationss": certificationss})


def achievementss_edit(request, id):
    achievementss = Achievements.objects.get(id=id)
    return render(request, "achievementss_edit.html", {"achievementss": achievementss})


def achievementss_update(request):
    global id
    email = request.session['email']
    customer = Customer.objects.get(email=email)
    if request.method == "POST":
        id = request.POST["id"]
        achievementss = Achievements.objects.get(id=id)
        achievementss = AchievementsForms(request.POST, instance=achievementss)
        print('hi')
        print(achievementss.errors)
        if achievementss.is_valid():
            print(achievementss.errors)
            achievementss.save()
            achievementss = Achievements.objects.filter(customer_id=customer.id)
            return redirect("/achievementss_details")
    return render(request, "achievementss_details.html", {"id": id})

def achievementss_delete(request, id):
    achievementss= Achievements.objects.get(id=id)
    achievementss.delete()
    return redirect("/achievementss_details")

def certificationss_edit(request, id):
    certificationss = Certifications.objects.get(id=id)
    return render(request, "certificationss_edit.html", {"certificationss": certificationss})


def certificationss_update(request):
    global id
    email = request.session['email']
    customer = Customer.objects.get(email=email)
    if request.method == "POST":
        id = request.POST["id"]
        certificationss = Certifications.objects.get(id=id)
        certificationss = CertificationsForms(request.POST, instance=certificationss)
        print('hi')
        print(certificationss.errors)
        if certificationss.is_valid():
            print(certificationss.errors)
            certificationss.save()
            certificationss = Certifications.objects.filter(customer_id=customer.id)
            return render(request, "customer_page.html", {"certificationss": certificationss})
    return render(request, "customer_page.html", {"id": id})






def download_resume(request):
    # Get the template for the resume content
    template_path = 'resume.html'
    template = get_template(template_path)
    context = {}  # Pass any necessary context data

    # Render the template with context data
    html = template.render(context)

    # Create a PDF response
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="resumefile.pdf"'

    # Generate PDF
    pisa_status = pisa.CreatePDF(html, dest=response)

    # If PDF generation failed
    if pisa_status.err:
        return HttpResponse('Failed to generate PDF: {}'.format(pisa_status.err))

    return response

def abcd(request):
    return render(request, "abcd.html", {})


def add_upload_resumess(request):
    email = request.session['email']
    customer = Customer.objects.get(email=email)
    if request.method == "POST":
        skills = Upload_ResumesForms(request.POST, request.FILES)
        print('hi')
        print("skills",skills.errors)
        if skills.is_valid():
            print(skills.errors)
            skills.save()
            return redirect("/view_upload_resumess")
    return render(request, "add_upload_resumess.html", {"id": customer.id})

def view_upload_resumess(request):
    email = request.session['email']
    customer = Customer.objects.get(email=email)
    resumess = Upload_Resume.objects.filter(customer_id=customer.id)
    print("hii")
    return render(request, "view_upload_resumess.html", {"resumess": resumess})


from django.core.mail import send_mail
from django.contrib import messages
from .models import Customer, Job_Notification
from .forms import Job_NotificationsForms  # Assuming you have a form class


from django.contrib import messages
from django.shortcuts import render, redirect
from .forms import Job_NotificationsForms
from .models import Job_Notification, Customer
from django.core.mail import send_mail

def add_job_notification(request):
    if request.method == "POST":
        form = Job_NotificationsForms(request.POST)
        if form.is_valid():
            companyname = form.cleaned_data['companyname']

            # ✅ Check for duplicate companyname
            if Job_Notification.objects.filter(companyname=companyname).exists():
                messages.error(request, f"❌ A job from '{companyname}' already exists.")
                return redirect("add_job_notification")

            # ✅ Save the new job notification
            job = form.save()

            # ✅ Send emails to matching customers
            matching_customers = Customer.objects.filter(primary_skill__icontains=job.primary_skill)
            email_count = 0

            for customer in matching_customers:
                subject = f"New Job Notification: {job.jobtitle} at {job.companyname}"
                message = f"""
Dear {customer.name},

We found a new job opportunity that matches your primary skill!

🔹 **Company**: {job.companyname}
🔹 **Job Title**: {job.jobtitle}
🔹 **Category**: {job.category}
🔹 **Location**: {job.location}
🔹 **Work Mode**: {job.workmode}
🔹 **Salary**: {job.salary}
🔹 **Skills Required**: {job.skillsrequired}
🔹 **Experience**: {job.experience}
🔹 **Responsibilities**: {job.responsibilities}
🔹 **Role**: {job.role}
🔹 **Application Link**: {job.application_link}
🔹 **Last Date to Apply**: {job.lastdatetoapply}
🔹 **Interview Date**: {job.interviewdate}

Apply soon if you're interested!

Best regards,  
Job Portal Team
                """
                send_mail(
                    subject,
                    message,
                    'devteamhub25@gmail.com',
                    [customer.email],
                    fail_silently=True,
                )
                email_count += 1

            messages.success(request, f"✅ Job added successfully and sent to {email_count} matching customers.")
            return redirect("/view_job_notifications")

    else:
        form = Job_NotificationsForms()

    return render(request, "add_job_notification.html", {"form": form})


def view_job_notifications(request):
    notifications = Job_Notification.objects.all()
    return render(request, "view_job_notifications.html", {"notifications": notifications})


def delete_job_notifications(request, id):
    notifications = Job_Notification.objects.get(id=id)
    notifications.delete()
    return redirect("/view_job_notifications")


def customer_view_job_notifications(request):
    notifications = Job_Notification.objects.all()
    return render(request, "customer_view_job_notifications.html", {"notifications": notifications})

def delete_upload_resumess(request, id):
    resumess = Upload_Resume.objects.get(id=id)
    resumess.delete()
    return redirect("/view_upload_resumess")

def job_notifications_edit(request, id):
    notifications = Job_Notification.objects.get(id=id)
    return render(request, "job_notifications_edit.html", {"notifications": notifications})


def job_notifications_update(request):
    global id
    email = request.session['email']
    if request.method == "POST":
        id = request.POST["id"]
        notifications = Job_Notification.objects.get(id=id)
        notifications = Job_NotificationsForms(request.POST, instance=notifications)
        print('hi')
        print(notifications.errors)
        if notifications.is_valid():
            print(notifications.errors)
            notifications.save()
            return redirect("/view_job_notifications")

    return render(request, "view_job_notifications.html", {"id": id,"email":email})


def add_files(request):
    if request.method == "POST":
        print("hii")
        form = Add_FilesForms(request.POST,request.FILES)
        print("hii")
        if form.is_valid():
            form.save()
        return redirect("/view_add_filess")
    return render(request, "add_files.html", {})

def view_add_filess(request):
    filess = Add_Files.objects.all()
    return render(request, "view_add_filess.html", {"filess": filess})


def delete_add_filess(request, id):
    filess = Add_Files.objects.get(id=id)
    filess.delete()
    return redirect("/view_add_filess")

def customer_view_add_filess(request):
    filess = Add_Files.objects.all()
    return render(request, "customer_view_add_filess.html", {"filess": filess})

def certificationss_delete(request, id):
    certificationss= Certifications.objects.get(id=id)
    certificationss.delete()
    return redirect("/certificationss_details")


def accept_customer(request, id):
    try:
        accept = Customer.objects.get(id=id)
        accept.status = 'Accepted'
        accept.save()

        # Send approval email to customer
        try:
            subject = "Account Approved - Digital Resume Maker"

            # HTML email content
            html_message = f"""
            <!DOCTYPE html>
            <html>
            <head>
                <meta charset="UTF-8">
                <title>Account Approved</title>
            </head>
            <body>
                <div style="font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto; padding: 20px;">
                    <div style="background: linear-gradient(135deg, #28a745 0%, #20c997 100%); color: white; padding: 30px; text-align: center; border-radius: 10px 10px 0 0;">
                        <h1 style="margin: 0;">✅ Account Approved!</h1>
                        <p style="margin-top: 10px;">Welcome to Digital Resume Maker</p>
                    </div>

                    <div style="background: #f9f9f9; padding: 30px; border: 1px solid #ddd; border-top: none; border-radius: 0 0 10px 10px;">
                        <h2 style="color: #28a745;">Dear {accept.name},</h2>

                        <p>Great news! Your account has been <strong style="color: #28a745;">approved</strong> by our admin team.</p>

                        <p>You can now:</p>
                        <ul style="padding-left: 20px;">
                            <li style="margin-bottom: 8px;">✅ Login to your account</li>
                            <li style="margin-bottom: 8px;">🤖 Generate AI-powered professional resumes</li>
                            <li style="margin-bottom: 8px;">🎨 Choose from multiple modern templates</li>
                            <li style="margin-bottom: 8px;">📥 Download resumes in PDF format</li>
                            <li style="margin-bottom: 8px;">💾 Save and edit your resumes anytime</li>
                        </ul>

                        <p>Your Login Credentials:</p>
                        <div style="background: white; padding: 15px; border-radius: 5px; margin: 15px 0;">
                            <p style="margin: 5px 0;"><strong>Email:</strong> {accept.email}</p>
                            <p style="margin: 5px 0;"><strong>Role:</strong> {accept.role}</p>
                        </div>

                        <div style="text-align: center; margin: 30px 0;">
                            <a style="display: inline-block; background: #28a745; color: white; padding: 12px 30px; text-decoration: none; border-radius: 5px; font-weight: bold;">Login Now & Create AI Resume →</a>
                        </div>

                        <p>Start building your professional resume with our AI-powered tools today!</p>

                        <p>Best regards,<br>
                        <strong>Digital Resume Maker Admin Team</strong></p>

                        <hr style="margin: 20px 0; border: none; border-top: 1px solid #ddd;">
                        <p style="font-size: 12px; color: #999; text-align: center;">
                            This is an automated message from Digital Resume Maker. Please do not reply to this email.
                        </p>
                    </div>
                </div>
            </body>
            </html>
            """

            # Plain text version
            plain_message = f"""
            Account Approved - Digital Resume Maker

            Dear {accept.name},

            Great news! Your account has been APPROVED by our admin team.

            You can now:
            ✅ Login to your account
            🤖 Generate AI-powered professional resumes
            🎨 Choose from multiple modern templates
            📥 Download resumes in PDF format
            💾 Save and edit your resumes anytime

            Your Login Credentials:
            Email: {accept.email}
            Role: {accept.role}

            Login URL: http://127.0.0.1:8000/login/

            Start building your professional resume with our AI-powered tools today!

            Best regards,
            Digital Resume Maker Admin Team
            """

            send_mail(
                subject,
                plain_message,
                settings.EMAIL_HOST_USER,
                [accept.email],
                html_message=html_message,
                fail_silently=False,
            )

            messages.success(request, f"Customer {accept.name} has been accepted and email notification sent!")

        except Exception as e:
            print(f"Email sending failed: {e}")
            messages.warning(request, f"Customer {accept.name} has been accepted but email notification failed!")

    except Customer.DoesNotExist:
        messages.error(request, "Customer not found!")

    return redirect('/view_users')


def reject_customer(request, id):
    try:
        reject = Customer.objects.get(id=id)
        reject.status = 'Rejected'
        reject.save()

        # Send rejection email to customer
        try:
            subject = "Account Status Update - Digital Resume Maker"

            # HTML email content
            html_message = f"""
            <!DOCTYPE html>
            <html>
            <head>
                <meta charset="UTF-8">
                <title>Account Status Update</title>
            </head>
            <body>
                <div style="font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto; padding: 20px;">
                    <div style="background: linear-gradient(135deg, #dc3545 0%, #c82333 100%); color: white; padding: 30px; text-align: center; border-radius: 10px 10px 0 0;">
                        <h1 style="margin: 0;">❌ Account Not Approved</h1>
                        <p style="margin-top: 10px;">Digital Resume Maker</p>
                    </div>

                    <div style="background: #f9f9f9; padding: 30px; border: 1px solid #ddd; border-top: none; border-radius: 0 0 10px 10px;">
                        <h2 style="color: #dc3545;">Dear {reject.name},</h2>

                        <p>We regret to inform you that your account registration has been <strong style="color: #dc3545;">rejected</strong> by our admin team.</p>

                        <p>Common reasons for rejection:</p>
                        <ul style="padding-left: 20px;">
                            <li style="margin-bottom: 8px;">❌ Incomplete or invalid information provided</li>
                            <li style="margin-bottom: 8px;">❌ Email address format is incorrect</li>
                            <li style="margin-bottom: 8px;">❌ Duplicate account detected</li>
                            <li style="margin-bottom: 8px;">❌ Does not meet our eligibility criteria</li>
                        </ul>

                        <div style="background: #fff3cd; border-left: 4px solid #ffc107; padding: 15px; margin: 20px 0;">
                            <p style="margin: 0; color: #856404;">
                                <strong>📞 Need Help?</strong><br>
                                If you have any questions or believe this is a mistake, please contact our support team.
                            </p>
                        </div>

                        <p>You can try registering again with correct information or reach out to our support team for assistance.</p>

                        <p>Best regards,<br>
                        <strong>Digital Resume Maker Admin Team</strong></p>

                        <hr style="margin: 20px 0; border: none; border-top: 1px solid #ddd;">
                        <p style="font-size: 12px; color: #999; text-align: center;">
                            This is an automated message from Digital Resume Maker. Please do not reply to this email.
                        </p>
                    </div>
                </div>
            </body>
            </html>
            """

            # Plain text version
            plain_message = f"""
            Account Status Update - Digital Resume Maker

            Dear {reject.name},

            We regret to inform you that your account registration has been REJECTED by our admin team.

            Common reasons for rejection:
            ❌ Incomplete or invalid information provided
            ❌ Email address format is incorrect
            ❌ Duplicate account detected
            ❌ Does not meet our eligibility criteria

            Need Help?
            If you have any questions or believe this is a mistake, please contact our support team.

            Contact Information:
            📧 Email: support@digitalresumemaker.com
            📞 Phone: +91 1234567890
            🕒 Support Hours: Mon-Fri, 9 AM - 6 PM

            You can try registering again with correct information or reach out to our support team for assistance.

            Best regards,
            Digital Resume Maker Admin Team
            """

            send_mail(
                subject,
                plain_message,
                settings.EMAIL_HOST_USER,
                [reject.email],
                html_message=html_message,
                fail_silently=False,
            )

            messages.success(request, f"Customer {reject.name} has been rejected and email notification sent!")

        except Exception as e:
            print(f"Email sending failed: {e}")
            messages.warning(request, f"Customer {reject.name} has been rejected but email notification failed!")

    except Customer.DoesNotExist:
        messages.error(request, "Customer not found!")

    return redirect('/view_users')


from django.template.loader import get_template
from django.http import HttpResponse, JsonResponse
from xhtml2pdf import pisa
from .models import Customer, Project, Education, Experience, Skills, Language, Achievements, Certifications, Hobbies, Career, Dec

def render_to_pdf(template_src, context_dict={}):
    template = get_template(template_src)
    html = template.render(context_dict)
    response = HttpResponse(content_type='application/pdf')
    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('Error creating PDF', status=500)
    return response



def download_resume1(request):
    email = request.session['email']
    customer = Customer.objects.filter(email=email).first()
    context = {
        "customers": [customer],
        "projects": Project.objects.filter(customer_id=customer.id),
        "educations": Education.objects.filter(customer_id=customer.id),
        "skills": Skills.objects.filter(customer_id=customer.id),
        "languages": Language.objects.filter(customer_id=customer.id),
        "experiences": Experience.objects.filter(customer_id=customer.id),
        "summarys": Career.objects.filter(customer_id=customer.id),
        "achievements": Achievements.objects.filter(customer_id=customer.id),
        "certifications": Certifications.objects.filter(customer_id=customer.id),
        "hobbies": Hobbies.objects.filter(customer_id=customer.id),
        "decs": Dec.objects.filter(customer_id=customer.id),
    }
    return render_to_pdf('resume_style1.html', context)

def download_resume2(request):
    email = request.session['email']
    customer = Customer.objects.filter(email=email).first()
    context = {
        "customers": [customer],
        "projects": Project.objects.filter(customer_id=customer.id),
        "educations": Education.objects.filter(customer_id=customer.id),
        "skills": Skills.objects.filter(customer_id=customer.id),
        "languages": Language.objects.filter(customer_id=customer.id),
        "experiences": Experience.objects.filter(customer_id=customer.id),
        "summarys": Career.objects.filter(customer_id=customer.id),
        "achievements": Achievements.objects.filter(customer_id=customer.id),
        "certifications": Certifications.objects.filter(customer_id=customer.id),
        "hobbies": Hobbies.objects.filter(customer_id=customer.id),
        "decs": Dec.objects.filter(customer_id=customer.id),
    }
    return render_to_pdf('resume_style2.html', context)

def download_resume3(request):
    email = request.session['email']
    customer = Customer.objects.filter(email=email).first()
    context = {
        "customers": [customer],
        "projects": Project.objects.filter(customer_id=customer.id),
        "educations": Education.objects.filter(customer_id=customer.id),
        "skills": Skills.objects.filter(customer_id=customer.id),
        "languages": Language.objects.filter(customer_id=customer.id),
        "experiences": Experience.objects.filter(customer_id=customer.id),
        "summarys": Career.objects.filter(customer_id=customer.id),
        "achievements": Achievements.objects.filter(customer_id=customer.id),
        "certifications": Certifications.objects.filter(customer_id=customer.id),
        "hobbies": Hobbies.objects.filter(customer_id=customer.id),
        "decs": Dec.objects.filter(customer_id=customer.id),
    }
    return render_to_pdf('resume_style3.html', context)


def ai_resume(request):
    email = request.session.get('email')
    if not email:
        messages.error(request, "Please login first!")
        return redirect('customer_login')

    customer = Customer.objects.get(email=email)

    # Fetch all related data for AUTO mode
    educations = Education.objects.filter(customer=customer)
    experiences = Experience.objects.filter(customer=customer)
    projects = Project.objects.filter(customer=customer)
    skills = Skills.objects.filter(customer=customer)
    certifications = Certifications.objects.filter(customer=customer)
    career = Career.objects.filter(customer=customer).first()
    achievements = Achievements.objects.filter(customer=customer)

    context = {
        'customer': customer,
        'educations': educations,
        'experiences': experiences,
        'projects': projects,
        'skills': skills,
        'certifications': certifications,
        'career': career,
        'achievements': achievements,
    }
    return render(request, "ai_resume.html", context)
