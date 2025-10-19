from django.db import models
from django.utils.safestring import mark_safe

# Create your models here.


class user(models.Model):
    name = models.EmailField()
    email = models.EmailField()
    phone = models.EmailField()
    password = models.CharField(max_length=8)
    role = models.CharField(max_length=10)

class news(models.Model):
    Heading = models.CharField(max_length=80)
    Description = models.TextField()
    Summary = models.TextField()
    NewsPhoto = models.ImageField(upload_to='photos',null=True,blank=True)

    def news_pic(self):
        if self.NewsPhoto:  # Check if the image exists
            return mark_safe(f'<img src="{self.NewsPhoto.url}" width="100"/>')
        return "No Image"

    news_pic.allow_tags = True

    def __str__(self):
        return self.Heading

class comment(models.Model):
    Name = models.CharField(max_length=25)
    Email = models.EmailField()
    Message = models.TextField()

    def __str__(self):
        return self.Name

class category(models.Model):
    Name = models.CharField(max_length=50)
    catimage = models.ImageField(upload_to="catimages",null=True)

    def __str__(self):
        return self.Name

class Policy(models.Model):
    Name = models.CharField(max_length=100)
    Summary = models.CharField(max_length=450)
    Description = models.TextField()
    Benifit = models.TextField(null=True)
    Eligibility = models.TextField(null=True)
    Docc = models.TextField(null=True)
    Category = models.ForeignKey(category,on_delete=models.CASCADE)
    Photo = models.ImageField(upload_to='photos')
    Caste = models.CharField(max_length=28,null=True)
    Income = models.IntegerField(null=True,blank=True)
    # caste , income

    def __str__(self):
        return self.Name
    def P_img(self):
        return mark_safe('<img src="{}" width="100">'.format(self.Photo.url))

    P_img.allow_tags = True


from django.db import models
from django.utils.safestring import mark_safe

class BaseApplication(models.Model):
    # Personal Information
    uid = models.ForeignKey(user,on_delete=models.CASCADE,null=True)
    pid = models.ForeignKey(Policy,on_delete=models.CASCADE,null=True,verbose_name="Pname")
    name = models.CharField(max_length=100)
    father = models.CharField(max_length=100)
    foccupation = models.CharField(max_length=100)
    mother = models.CharField(max_length=100)
    moccupation = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    gender = models.CharField(max_length=10)
    passport_size_photo = models.ImageField(upload_to='documents/')
    eletric_bill = models.ImageField(upload_to='documents/')
    address = models.TextField()
    district = models.CharField(max_length=100,null=True)
    state = models.CharField(max_length=100,null=True)
    pincode = models.CharField(max_length=10,null=True)
    aadhar_card = models.FileField(upload_to='documents/')
    aadhar = models.CharField(max_length=12)
    pan_card = models.ImageField(upload_to='documents/')
    pan = models.CharField(max_length=10)
    pass_book = models.ImageField(upload_to='documents/')
    acc_no = models.CharField(max_length=20)
    income_certificate = models.FileField(upload_to='documents/')
    annual_inc = models.CharField(max_length=50)
    nationality = models.CharField(max_length=50)
    caste = models.CharField(max_length=10)
    cast_certificate = models.FileField(upload_to='documents/')
    # Status
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default='Pending',choices=[('Pending','Pending'),('Approved','Approved')])

    def __str__(self):
        return self.name

    def get_detailed_application(self):
        category_map = {
            "Health": HealthApplication,
            "Education": EducationApplication,
            "Women": WomenApplication,
            "Financial": FinancialApplication,
            "Children": ChildrenApplication,
            "Business": BusinessApplication,
            "Agricultural": AgriculturalApplication,
        }

        category_name = self.pid.Category.Name  # Assuming this is how it's structured
        model_class = category_map.get(category_name)

        if model_class:
            try:
                return model_class.objects.get(id=self.id)
            except model_class.DoesNotExist:
                return None
        return None

    # Image display methods
    def passport_photo_img(self):
        if self.passport_size_photo:
            return mark_safe('<img src="{}" width="100">'.format(self.passport_size_photo.url))
        return ""

    passport_photo_img.allow_tags = True

    def pan_card_img(self):
        if self.pan_card:
            return mark_safe('<img src="{}" width="100">'.format(self.pan_card.url))
        return ""

    pan_card_img.allow_tags = True

    def pass_book_img(self):
        if self.pass_book:
            return mark_safe('<img src="{}" width="100">'.format(self.pass_book.url))
        return ""

    pass_book_img.allow_tags = True

    def eletric_bill_img(self):
        if self.eletric_bill:
            return mark_safe('<img src="{}" width="100">'.format(self.eletric_bill.url))
        return ""

    eletric_bill_img.allow_tags = True


class EducationApplication(BaseApplication):
    education = models.CharField(max_length=20)
    enroll = models.CharField(max_length=50)
    school_university = models.CharField(max_length=100)
    recent_marksheet_proof = models.FileField(upload_to='documents/')
    schl_leaving = models.FileField(upload_to='documents/')


class WomenApplication(BaseApplication):
    marital_status = models.CharField(max_length=20)
    merragie_certificate = models.FileField(upload_to='documents/', blank=True, null=True)
    rationnum = models.CharField(max_length=20)
    education = models.CharField(max_length=20)
    school_leaving = models.FileField(upload_to='documents/')
    marksheet = models.FileField(upload_to='documents/')
    voterid = models.FileField(upload_to='documents/')
    employment = models.CharField(max_length=20)


class FinancialApplication(BaseApplication):
    textation = models.CharField(max_length=100)
    Acnumber = models.CharField(max_length=20)
    ifsc = models.CharField(max_length=20)
    bank = models.CharField(max_length=100)
    branch = models.CharField(max_length=100)
    account_type = models.CharField(max_length=20)


class AgriculturalApplication(BaseApplication):
    farmer_cat = models.CharField(max_length=20)
    farmer_type = models.CharField(max_length=20)
    land_hold = models.CharField(max_length=20)
    land_ownership = models.CharField(max_length=20)
    land_ownership_proof = models.FileField(upload_to='documents/')
    land_record = models.CharField(max_length=50)
    crop_type = models.CharField(max_length=20)
    crop_insurance = models.FileField(upload_to='documents/')
    irrigation_type = models.CharField(max_length=20)
    farming_method = models.CharField(max_length=20)
    farming_license = models.FileField(upload_to='documents/')
    cultivation = models.CharField(max_length=20)
    kcc = models.CharField(max_length=20)
    soil_type = models.CharField(max_length=20)
    soil_health = models.FileField(upload_to='documents/')


class HealthApplication(BaseApplication):
    blood_group = models.CharField(max_length=5)
    is_disabled = models.BooleanField(default=False)
    dis_certificate = models.FileField(upload_to='documents/', blank=True, null=True)
    medical_report = models.FileField(upload_to='documents/')
    school_type = models.CharField(max_length=20,null=True)


class BusinessApplication(BaseApplication):
    businessname = models.CharField(max_length=100)
    owner_name = models.CharField(max_length=100)
    business_type = models.CharField(max_length=50)
    Regisnumber = models.CharField(max_length=50)
    anl_turn_over = models.CharField(max_length=50)
    gst = models.CharField(max_length=50)
    bussiness_pan = models.FileField(upload_to='business_docs/')
    busiadd = models.TextField()
    numofemp = models.CharField(max_length=10)
    industry_type = models.CharField(max_length=50)


class ChildrenApplication(BaseApplication):
    sclname = models.CharField(max_length=100)
    scladd = models.CharField(max_length=200)
    std = models.CharField(max_length=20)
    birth_certi = models.FileField(upload_to='children_docs/')
    child_pic = models.ImageField(upload_to='children_photos/')
    is_disabled = models.BooleanField(default=False)
    dis_certificate = models.FileField(upload_to='children_docs/', blank=True, null=True)

    def save(self, *args, **kwargs):
        if not self.is_disabled:
            self.dis_certificate = None
        super().save(*args, **kwargs)


class contact(models.Model):
    name = models.CharField(max_length=80)
    phone = models.BigIntegerField()
    email = models.EmailField()
    message = models.TextField()

