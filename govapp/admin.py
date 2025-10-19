from django.contrib import admin
from django.utils.html import format_html
from .models import *
from django.http import HttpResponse
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import inch
from reportlab.lib import colors

def export_to_pdf(modeladmin, request, queryset):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="applications_report.pdf"'

    doc = SimpleDocTemplate(response, pagesize=letter, rightMargin=30, leftMargin=30, topMargin=40, bottomMargin=20)
    styles = getSampleStyleSheet()
    elements = []

    # Custom styles
    title_style = ParagraphStyle(
        name="TitleStyle",
        parent=styles['Title'],
        fontSize=20,
        alignment=TA_CENTER,
        spaceAfter=20,
    )

    field_style = ParagraphStyle(
        name="FieldStyle",
        fontSize=10,
        spaceAfter=4,
        leading=14,
    )

    # Header Title
    elements.append(Paragraph("GovConnect - Applications Report", title_style))
    elements.append(Spacer(1, 12))

    for obj in queryset:
        try:
            category = obj.pid.Category.Name if obj.pid and obj.pid.Category else "N/A"
        except:
            category = "N/A"

        # List of fields to show
        field_data = [
            ["Name:", obj.name, "Email:", obj.email],
            ["Phone:", obj.phone, "Aadhar:", obj.aadhar],
            ["PAN:", obj.pan, "Gender:", obj.gender],
            ["Caste:", obj.caste, "Status:", obj.status],
            ["Policy:", obj.pid.Name if obj.pid else 'N/A', "Category:", category],
            ["Created At:", obj.created_at.strftime('%Y-%m-%d %H:%M'), "", ""],
        ]

        # Convert all to Paragraphs for clean text
        table_data = [
            [Paragraph(f"<b>{label}</b> {value}", field_style), Paragraph(f"<b>{label2}</b> {value2}", field_style)]
            for label, value, label2, value2 in field_data
        ]

        # Create the borderless table
        t = Table(table_data, colWidths=[3 * inch, 3 * inch])
        t.setStyle(TableStyle([
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
            # No borders or grid
        ]))

        elements.append(t)
        elements.append(Spacer(1, 6))
        elements.append(HRFlowable(width="100%", thickness=0.5, color=colors.grey))
        elements.append(Spacer(1, 10))

    doc.build(elements)
    return response

export_to_pdf.short_description = "Export to PDF"



# Register your models here.

class show_user(admin.ModelAdmin):
    list_display = ['name','email','phone','password','role']

admin.site.register(user,show_user)


@admin.register(contact)
class showcontact(admin.ModelAdmin):
    list_display = ["name","email","phone","message"]

class show_comment(admin.ModelAdmin):
    list_display = ['Name','Email','Message']

admin.site.register(comment,show_comment)

class show_news(admin.ModelAdmin):
    list_display = ['Heading','Description','Summary','news_pic']

admin.site.register(news,show_news)

class show_cat(admin.ModelAdmin):
    list_display = ['Name','catimage']

admin.site.register(category,show_cat)

class show_policy(admin.ModelAdmin):
    list_display = ['Name','Summary','Description','P_img','Category','Benifit','Eligibility','Docc']

admin.site.register(Policy,show_policy)
#
# from django.contrib import admin
# from django.utils.html import format_html
# from django.urls import reverse
# from django.utils.safestring import mark_safe
# from .models import UserProfile
#
#
# class UserProfileAdmin(admin.ModelAdmin):
#     list_display = ('name', 'email', 'phone', 'gender', 'view_details')
#     search_fields = ('name', 'email', 'phone', 'aadhar', 'pan', 'acc_no')
#     list_filter = ('gender', 'education', 'caste')
#
#     def view_details(self, obj):
#         url = reverse('admin:%s_%s_change' % (obj._meta.app_label, obj._meta.model_name), args=[obj.pk])
#         return format_html('<a href="{}" class="button">View</a>', url)
#
#     view_details.short_description = "Details"
#
#     fieldsets = (
#         ('Basic Information', {
#             'fields': ('name', 'father', 'foccupation', 'mother', 'moccupation', 'email', 'phone', 'gender', 'address')
#         }),
#         ('Documents', {
#             'fields': (
#             'passport_size_photo', 'electric_bill', 'aadhar_card', 'pan_card', 'pass_book', 'income_certificate',
#             'caste_certificate')
#         }),
#         ('Bank Details', {
#             'fields': ('acc_no', 'ifsc', 'bank', 'branch', 'annual_inc')
#         }),
#         ('Education Details', {
#             'fields': ('education', 'enroll')
#         }),
#         ('Other Details', {
#             'fields': ('nationality', 'caste')
#         }),
#     )
#
#
# admin.site.register(UserProfile, UserProfileAdmin)

from django.contrib import admin
from .models import (
    BaseApplication,
    EducationApplication,
    WomenApplication,
    FinancialApplication,
    AgriculturalApplication,
    BusinessApplication,
    HealthApplication,
    ChildrenApplication
)

class BaseApplicationAdmin(admin.ModelAdmin):
    list_display = ('name','pid', 'email', 'phone', 'status', 'created_at','view_details_link')
    list_filter = ('status', 'gender', 'caste','created_at')
    search_fields = ('name', 'email', 'phone', 'aadhar', 'pan')
    readonly_fields = ('passport_photo_img', 'pan_card_img', 'pass_book_img', 'eletric_bill_img')
    actions = [export_to_pdf]

    def view_details_link(self, obj):
        detailed_obj = obj.get_detailed_application()
        if detailed_obj:
            model_name = detailed_obj.__class__.__name__.lower()
            app_label = detailed_obj._meta.app_label
            return format_html(
                '<a href="/admin/{}/{}/{}/change/">View Details</a>',
                app_label, model_name, detailed_obj.id
            )
        return "N/A"

    view_details_link.short_description = "Detailed View"
class EducationApplicationAdmin(admin.ModelAdmin):
    list_display = ('name', 'education', 'school_university', 'status')
    list_filter = ('education', 'status')
    search_fields = ('name', 'email', 'enroll', 'school_university')
    readonly_fields = BaseApplicationAdmin.readonly_fields

class WomenApplicationAdmin(admin.ModelAdmin):
    list_display = ('name', 'marital_status', 'education', 'employment', 'status')
    list_filter = ('marital_status', 'education', 'employment', 'status')
    search_fields = ('name', 'email', 'rationnum')
    readonly_fields = BaseApplicationAdmin.readonly_fields

class FinancialApplicationAdmin(admin.ModelAdmin):
    list_display = ('name', 'account_type', 'bank', 'branch', 'status')
    list_filter = ('account_type', 'status')
    search_fields = ('name', 'email', 'Acnumber', 'ifsc', 'bank')
    readonly_fields = BaseApplicationAdmin.readonly_fields

class AgriculturalApplicationAdmin(admin.ModelAdmin):
    list_display = ('name', 'farmer_cat', 'farmer_type', 'crop_type', 'status')
    list_filter = ('farmer_cat', 'farmer_type', 'crop_type', 'status')
    search_fields = ('name', 'email', 'land_record', 'kcc')
    readonly_fields = BaseApplicationAdmin.readonly_fields

class BusinessApplicationAdmin(admin.ModelAdmin):
    list_display = ('name', 'businessname', 'business_type', 'industry_type', 'status')
    list_filter = ('business_type', 'industry_type', 'status')
    search_fields = ('name', 'businessname', 'Regisnumber', 'gst')
    readonly_fields = BaseApplicationAdmin.readonly_fields

class HealthApplicationAdmin(admin.ModelAdmin):
    list_display = ('name', 'blood_group', 'is_disabled', 'school_type', 'status')
    list_filter = ('blood_group', 'is_disabled', 'school_type', 'status')
    search_fields = ('name', 'email', 'phone')
    readonly_fields = BaseApplicationAdmin.readonly_fields

class ChildrenApplicationAdmin(admin.ModelAdmin):
    list_display = ('name', 'sclname', 'std', 'is_disabled', 'status')
    list_filter = ('std', 'is_disabled', 'status')
    search_fields = ('name', 'sclname', 'scladd')
    readonly_fields = BaseApplicationAdmin.readonly_fields

# Register your models here
admin.site.register(BaseApplication, BaseApplicationAdmin)
admin.site.register(EducationApplication, EducationApplicationAdmin)
admin.site.register(WomenApplication, WomenApplicationAdmin)
admin.site.register(FinancialApplication, FinancialApplicationAdmin)
admin.site.register(AgriculturalApplication, AgriculturalApplicationAdmin)
admin.site.register(BusinessApplication, BusinessApplicationAdmin)
admin.site.register(HealthApplication, HealthApplicationAdmin)
admin.site.register(ChildrenApplication, ChildrenApplicationAdmin)
