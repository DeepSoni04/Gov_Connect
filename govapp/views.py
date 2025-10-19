import json

from django.forms import model_to_dict
from django.shortcuts import render, redirect , get_object_or_404
from .models import *
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
import google.generativeai as genai
from django.contrib import messages
from .models import category
import razorpay
from django.conf import settings

# Create your views here.

catdata = category.objects.all()
def index(requset):
    newsdata = news.objects.all()
    context={
        "news":newsdata,
        "cat":catdata,
    }
    return render(requset,"index.html",context)

def about(request):
    newsdata = news.objects.all()
    context = {
        "cat": catdata,
        "news": newsdata,
    }
    return render(request, "about.html",context)

def login(request):
    context = {
        "cat": catdata,
    }
    return render(request,"login.html")


def registerpage(request):
    context = {
        "cat": catdata,
    }
    return render(request,"register.html",context)


def register(request):
    context = {
        "cat": catdata,
    }
    uname = request.POST.get("name")
    uemail = request.POST.get("email")
    uphone = request.POST.get("phone")
    upass = request.POST.get("pass")
    urole = request.POST.get("role")

    insert = user(name=uname, email=uemail, phone=uphone, password=upass, role=urole)
    insert.save()
    return render(request,"login.html",context)


def fetchlog(request):
    uemail = request.POST.get("email")
    upass = request.POST.get("pass")
    context ={
        "cat":catdata,
    }

    try:
        userdata = user.objects.get(email=uemail,password=upass)
        print(upass)

        request.session["log_id"] = userdata.id
        request.session["log_name"] = userdata.name
        request.session["log_email"] = userdata.email
    except:
        print("failure")
        userdata = None

    if userdata is not None:
        return redirect("/")
    else:
        messages.error(request,"invalid Email or Password")

    return render(request,"login.html",context)

def blog_detail(request ,id):
    print(id)
    fetchdata = news.objects.get(id=id)
    context = {
        "data":fetchdata,
        "cat":catdata,
    }
    return render(request, "blog-details.html",context)

def add_comment(request):  # Renamed function to avoid conflict
        if request.method == "POST":
            name = request.POST.get("name")
            email = request.POST.get("email")
            msg = request.POST.get("message")

            print(name)
            print(email)
            print(msg)

            insert = comment(Name=name, Email=email, Message=msg)  # Corrected model instantiation
            insert.save()
        return redirect("blog-details.html")

def contactpage(request):
    context = {
        "cat": catdata,
    }
    if request.method == "POST":
        Name = request.POST.get("name")
        Email = request.POST.get("email")
        Phone = request.POST.get("phone")
        Query = request.POST.get("message")

        print(Name)
        print(Email)
        print(Phone)
        print(Query)

        storedata = contact(name=Name,email=Email,phone=Phone,message=Query)
        storedata.save()
        messages.success(request,"Thank you for contacting us , we will get back to you soon")
    return render(request,"contact.html",context)

def addcontact(request):
    context={
        "cat": catdata,
    }
    Name = request.POST.get("name")
    Email = request.POST.get("email")
    Phone = request.POST.get("phone")
    Query = request.POST.get("message")

    print(Name)
    print(Email)
    print(Phone)
    print(Query)

    return render(request,"blog-details.html",context)

def view_policy(request,id):
    getdata = Policy.objects.filter(Category=id)
    catdata2 = category.objects.get(id=id)

    context = {
        "catdata": catdata2,
        "cat":catdata,
        "fetchdata":getdata
    }
    return render(request,"policy.html",context)

def singlepolicy(request, single_id):
    getdata = Policy.objects.get(id=single_id)

    context = {
        "cat":catdata,
        "fetchdata":getdata,
        "policyid":single_id
    }
    return render(request,"single_policy.html",context)

def apl_policy(request,pid):
    newpolicydata=Policy.objects.get(id=pid)
    newcat=newpolicydata.Category
    context={
        "cat":catdata,
        "newcat":newcat,
        "data":newpolicydata,
        "pid":pid
    }
    return render(request,"apply_policy.html",context)

def add_application(request,id):

    return redirect("/")


# def add_application(request, id):
#     # Get the category or return 404 if not found
#     categoryData = category.objects.get(id=id)
#     # name = request.session["log_name"]
#
#     if request.method == 'POST':
#         try:
#             # Common fields for all applications
#             common_data = {
#                 'name': request.POST.get('name'),
#                 'father': request.POST.get('father'),
#                 'foccupation': request.POST.get('foccupation'),
#                 'mother': request.POST.get('mother'),
#                 'moccupation': request.POST.get('moccupation'),
#                 'email': request.POST.get('email'),
#                 'phone': request.POST.get('phone'),
#                 'gender': request.POST.get('gender'),
#                 'passport_size_photo': request.FILES.get('passport_size_photo'),
#                 'address': request.POST.get('address'),
#                 'district': request.POST.get('district'),
#                 'state': request.POST.get('state'),
#                 'pincode': request.POST.get('pincode'),
#                 'aadhar_card': request.FILES.get('aadhar_card'),
#                 'aadhar': request.POST.get('aadhar'),
#                 'pan_card': request.FILES.get('pan_card'),
#                 'pan': request.POST.get('pan'),
#                 'pass_book': request.FILES.get('pass_book'),
#                 'acc_no': request.POST.get('acc_no'),
#                 'income_certificate': request.FILES.get('income_certificate'),
#                 'annual_inc': request.POST.get('annual_inc'),
#                 'nationality': request.POST.get('nationality'),
#                 'caste': request.POST.get('caste'),
#                 'cast_certificate': request.FILES.get('cast_certificate'),
#                 'eletric_bill': request.FILES.get('eletric_bill'),
#                 'category': category,  # Add category relationship
#             }
#
#             # Handle each category type
#             if category.Name == "Education":
#                 application = EducationApplication.objects.create(
#                     **common_data,
#                     education=request.POST.get('education'),
#                     enroll=request.POST.get('enroll'),
#                     school_university=request.POST.get('school_university'),
#                     recent_marksheet=request.FILES.get('recent_marksheet_proof'),
#                     schl_leaving=request.FILES.get('schl_leaving')
#                 )
#                 application.save()
#
#             elif category.Name == "Agricultural":
#                 application = AgriculturalApplication.objects.create(
#                     **common_data,
#                     farmer_cat=request.POST.get('farmer_cat'),
#                     farmer_type=request.POST.get('farmer_type'),
#                     land_hold=request.POST.get('land_hold'),
#                     land_ownership=request.POST.get('land_ownership'),
#                     land_ownership_proof=request.FILES.get('land_ownership_proof'),
#                     land_record=request.POST.get('land_record'),
#                     crop_type=request.POST.get('crop_type'),
#                     crop_insurance=request.FILES.get('crop_insurance'),
#                     irrigation_type=request.POST.get('irrigation_type'),
#                     farming_method=request.POST.get('farming_method'),
#                     farming_license=request.FILES.get('farming_license'),
#                     cultivation=request.POST.get('cultivation'),
#                     kcc=request.POST.get('kcc'),
#                     soil_type=request.POST.get('soil_type'),
#                     soil_health=request.FILES.get('soil_health')
#                 )
#                 application.save()
#
#             elif category.Name == "Health":
#                 application = HealthApplication.objects.create(
#                     **common_data,
#                     blood_group=request.POST.get('blood_group'),
#                     is_disabled=request.POST.get('dis') == 'Yes',
#                     dis_certificate=request.FILES.get('dis_certificate'),
#                     medical_report=request.FILES.get('medical_report'),
#                     school_type=request.POST.get('school_type')
#                 )
#                 application.save()
#
#             elif category.Name == "Financial":
#                 application = FinancialApplication.objects.create(
#                     **common_data,
#                     textation=request.POST.get('textation'),
#                     Acnumber=request.POST.get('Acnumber'),
#                     ifsc=request.POST.get('ifsc'),
#                     bank=request.POST.get('bank'),
#                     branch=request.POST.get('branch'),
#                     account_type=request.POST.get('account_type')
#                 )
#                 application.save()
#
#             elif category.Name == "Women":
#                 application = WomenApplication.objects.create(
#                     **common_data,
#                     marital_status=request.POST.get('marital_status'),
#                     merragie_certificate=request.FILES.get('merragie_certificate'),
#                     rationnum=request.POST.get('rationnum'),
#                     education=request.POST.get('education'),
#                     school_leaving=request.FILES.get('school_leaving'),
#                     marksheet=request.FILES.get('marksheet'),
#                     voterid=request.FILES.get('voterid'),
#                     employment_status=request.POST.get('employment')
#                 )
#                 application.save()
#
#             elif category.Name == "Children":
#                 application = ChildrenApplication.objects.create(
#                     **common_data,
#                     sclname=request.POST.get('sclname'),
#                     scladd=request.POST.get('scladd'),
#                     std=request.POST.get('std'),
#                     birth_certi=request.FILES.get('birth_certi'),
#                     child_pic=request.FILES.get('child_pic'),
#                     is_disabled=request.POST.get('dis') == 'Yes',
#                     dis_certificate=request.FILES.get('dis_certificate')
#                 )
#                 application.save()
#
#             elif category.Name == "Business":
#                 application = BusinessApplication.objects.create(
#                     **common_data,
#                     businessname=request.POST.get('businessname'),
#                     owner_name=request.POST.get('owner_name'),
#                     business_type=request.POST.get('business_type'),
#                     Regisnumber=request.POST.get('Regisnumber'),
#                     anl_turn_over=request.POST.get('anl_turn_over'),
#                     gst=request.POST.get('gst'),
#                     bussiness_pan=request.FILES.get('bussiness_pan'),
#                     busiadd=request.POST.get('busiadd'),
#                     numofemp=request.POST.get('numofemp'),
#                     industry_type=request.POST.get('industry_type')
#                 )
#                 application.save()
#
#             messages.success(request, f'Hello ,{categoryData.Name} application submitted successfully!')
#             return redirect('/')
#
#         except Exception as e:
#             messages.error(request, f'Error submitting application: {str(e)}')
#             return redirect("/")
#
#     # If not POST request, redirect to form
#     return redirect("/")

def add_application(request, id):
    # Get the category or return 404 if not found
    uid = request.session["log_id"]
    try:
        category_obj = category.objects.get(id=id)
    except category.DoesNotExist:
        messages.error(request, 'Category not found')
        return redirect('/')

    if request.method == 'POST':
        try:
            # Common fields for all applications

            uid = request.session["log_id"]
            userid = user.objects.get(id=uid)

            poid = request.POST.get('pid')
            policyid = Policy.objects.get(id=poid)

            common_data = {
                'uid':userid,
                'name': request.POST.get('name'),
                'pid': policyid,
                'father': request.POST.get('father'),
                'foccupation': request.POST.get('foccupation'),
                'mother': request.POST.get('mother'),
                'moccupation': request.POST.get('moccupation'),
                'email': request.POST.get('email'),
                'phone': request.POST.get('phone'),
                'gender': request.POST.get('gender'),
                'passport_size_photo': request.FILES.get('passport_size_photo'),
                'address': request.POST.get('address'),
                'district': request.POST.get('district'),
                'state': request.POST.get('state'),
                'pincode': request.POST.get('pincode'),
                'aadhar_card': request.FILES.get('aadhar_card'),
                'aadhar': request.POST.get('aadhar'),
                'pan_card': request.FILES.get('pan_card'),
                'pan': request.POST.get('pan'),
                'pass_book': request.FILES.get('pass_book'),
                'acc_no': request.POST.get('acc_no'),
                'income_certificate': request.FILES.get('income_certificate'),
                'annual_inc': request.POST.get('annual_inc'),
                'nationality': request.POST.get('nationality'),
                'caste': request.POST.get('caste'),
                'cast_certificate': request.FILES.get('cast_certificate'),
                'eletric_bill': request.FILES.get('eletric_bill'),
                # 'category': category_obj,  # Use the category object we fetched
            }

            print(common_data)

            # Remove None values from files to avoid null assignment
            for field in ['passport_size_photo', 'aadhar_card', 'pan_card', 'pass_book',
                          'income_certificate', 'cast_certificate', 'eletric_bill']:
                if common_data[field] is None:
                    del common_data[field]

            # Handle each category type
            if category_obj.Name == "Education":
                education_data = {
                    'education': request.POST.get('education'),
                    'enroll': request.POST.get('enroll'),
                    'school_university': request.POST.get('school_university'),
                    'recent_marksheet': request.FILES.get('recent_marksheet_proof'),
                    'schl_leaving': request.FILES.get('schl_leaving'),
                }
                # Remove None values for files
                for field in ['recent_marksheet', 'schl_leaving']:
                    if education_data[field] is None:
                        del education_data[field]

                application = EducationApplication.objects.create(
                    **common_data,
                    **education_data
                )

            elif category_obj.Name == "Agricultural":
                agricultural_data = {
                    'farmer_cat': request.POST.get('farmer_cat'),
                    'farmer_type': request.POST.get('farmer_type'),
                    'land_hold': request.POST.get('land_hold'),
                    'land_ownership': request.POST.get('land_ownership'),
                    'land_ownership_proof': request.FILES.get('land_ownership_proof'),
                    'land_record': request.POST.get('land_record'),
                    'crop_type': request.POST.get('crop_type'),
                    'crop_insurance': request.FILES.get('crop_insurance'),
                    'irrigation_type': request.POST.get('irrigation_type'),
                    'farming_method': request.POST.get('farming_method'),
                    'farming_license': request.FILES.get('farming_license'),
                    'cultivation': request.POST.get('cultivation'),
                    'kcc': request.POST.get('kcc'),
                    'soil_type': request.POST.get('soil_type'),
                    'soil_health': request.FILES.get('soil_health'),
                }
                # Remove None values for files
                for field in ['land_ownership_proof', 'crop_insurance', 'farming_license', 'soil_health']:
                    if agricultural_data[field] is None:
                        del agricultural_data[field]

                application = AgriculturalApplication.objects.create(
                    **common_data,
                    **agricultural_data
                )

            elif category_obj.Name == "Health":
                health_data = {
                    'blood_group': request.POST.get('blood_group'),
                    'is_disabled': request.POST.get('dis') == 'Yes',
                    'dis_certificate': request.FILES.get('dis_certificate'),
                    'medical_report': request.FILES.get('medical_report'),
                    'school_type': request.POST.get('school_type'),
                }
                # Remove None values for files
                for field in ['dis_certificate', 'medical_report']:
                    if health_data[field] is None:
                        del health_data[field]

                application = HealthApplication.objects.create(
                    **common_data,
                    **health_data
                )

            elif category_obj.Name == "Financial":
                financial_data = {
                    'textation': request.POST.get('textation'),
                    'Acnumber': request.POST.get('Acnumber'),
                    'ifsc': request.POST.get('ifsc'),
                    'bank': request.POST.get('bank'),
                    'branch': request.POST.get('branch'),
                    'account_type': request.POST.get('account_type'),
                }

                application = FinancialApplication.objects.create(
                    **common_data,
                    **financial_data
                )

            elif category_obj.Name == "Women":
                women_data = {
                    'marital_status': request.POST.get('marital_status'),
                    'merragie_certificate': request.FILES.get('merragie_certificate'),
                    'rationnum': request.POST.get('rationnum'),
                    'education': request.POST.get('education'),
                    'school_leaving': request.FILES.get('school_leaving'),
                    'marksheet': request.FILES.get('marksheet'),
                    'voterid': request.FILES.get('voterid'),
                    'employment_status': request.POST.get('employment'),
                }
                # Remove None values for files
                for field in ['merragie_certificate', 'school_leaving', 'marksheet', 'voterid']:
                    if women_data[field] is None:
                        del women_data[field]

                application = WomenApplication.objects.create(
                    **common_data,
                    **women_data
                )

            elif category_obj.Name == "Children":
                children_data = {
                    'sclname': request.POST.get('sclname'),
                    'scladd': request.POST.get('scladd'),
                    'std': request.POST.get('std'),
                    'birth_certi': request.FILES.get('birth_certi'),
                    'child_pic': request.FILES.get('child_pic'),
                    'is_disabled': request.POST.get('dis') == 'Yes',
                    'dis_certificate': request.FILES.get('dis_certificate'),
                }
                # Remove None values for files
                for field in ['birth_certi', 'child_pic', 'dis_certificate']:
                    if children_data[field] is None:
                        del children_data[field]

                application = ChildrenApplication.objects.create(
                    **common_data,
                    **children_data
                )

            elif category_obj.Name == "Business":
                business_data = {
                    'businessname': request.POST.get('businessname'),
                    'owner_name': request.POST.get('owner_name'),
                    'business_type': request.POST.get('business_type'),
                    'Regisnumber': request.POST.get('Regisnumber'),
                    'anl_turn_over': request.POST.get('anl_turn_over'),
                    'gst': request.POST.get('gst'),
                    'bussiness_pan': request.FILES.get('bussiness_pan'),
                    'busiadd': request.POST.get('busiadd'),
                    'numofemp': request.POST.get('numofemp'),
                    'industry_type': request.POST.get('industry_type'),
                }
                # Remove None values for files
                if business_data['bussiness_pan'] is None:
                    del business_data['bussiness_pan']

                application = BusinessApplication.objects.create(
                    **common_data,
                    **business_data
                )

            client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_SECRET_KEY))
            order_amount = (29*100)  # Razorpay needs amount in paise
            razorpay_order = client.order.create({
                "amount": order_amount,
                "currency": "INR",
                "receipt": f"order_rcptid_{uid}",
                "payment_capture": "1",
            })

            print(f'Hello, {category_obj.Name} application submitted successfully!')
            return render(request, "payment.html", {
                "razorpay_order_id": razorpay_order['id'],
                "amount": order_amount,
                "key": settings.RAZORPAY_KEY_ID,
                "currency": "INR",
            })


        except Exception as e:
            print(e)
            messages.error(request, f'Error submitting application: {str(e)}')
            return redirect("/")

    # If not POST request, redirect to form
    return redirect("/")

def logout(request):
    try:
        del request.session["log_id"]
        del request.session["log_name"]
        del request.session["log_email"]
    except:
        pass
    return redirect("/")

from django.shortcuts import render
from .models import (
    EducationApplication,
    HealthApplication,
    WomenApplication,
    FinancialApplication,
    ChildrenApplication,
    BusinessApplication,
    AgriculturalApplication
)
from django.forms.models import model_to_dict
from django.db.models.fields.files import FieldFile


# Utility function to handle conversion of ImageField and other fields to JSON serializable data
def get_all_fields(instance):
    data = {}
    for field in instance._meta.get_fields():
        if field.concrete and not field.many_to_many and not field.is_relation:
            value = getattr(instance, field.name)
            if isinstance(value, FieldFile):
                # Handle file/image fields
                data[field.name] = value.url if value and hasattr(value, 'url') else None
            else:
                data[field.name] = value
    return data


# View to show the list of applied policies for the logged-in user
def my_applied_policies(request):
    user_id = request.session.get("log_id")
    data = []

    def add_application(model, category_name):
        apps = model.objects.filter(uid=user_id)
        for app in apps:
            base_data = get_all_fields(app)
            data.append({
                "id": app.id,
                "category": category_name,
                "fields": base_data,
            })

    # Fetch applications from various categories
    add_application(EducationApplication, "Education")
    add_application(HealthApplication, "Health")
    add_application(WomenApplication, "Women")
    add_application(FinancialApplication, "Financial")
    add_application(ChildrenApplication, "Children")
    add_application(BusinessApplication, "Business")
    add_application(AgriculturalApplication, "Agricultural")

    print(data)

    # Render the page with the fetched policy data
    return render(request, "myapplications.html", {"data": data,"cat":catdata})

def policy_details(request,id):
    # Get the 'id' from the URL query parameters
    policy_id = id

    if policy_id:
        # Retrieve the policy data based on the 'id' passed in the URL
        policy = get_object_or_404(Policy, id=policy_id)

        # Pass the policy object to the template
        return render(request, 'policydetails.html', {'policy': policy})
    else:
        # If no id is passed, you can return an error page or redirect
        return render(request, 'policy_not_found.html')  # Customize this as needed
