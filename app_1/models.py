from django.db import models
import re
from datetime import date,datetime
import bcrypt

# Create your models here.
class User_Manager(models.Manager):
    def create_new_user_validator(self,postData):
        # print("MMMMM create_new_user_validator ")
        # print("models.py postData")
        # print(postData)
        errors={}
        # retrieve data from passed request.POST(postData)
        first_name=postData.get('first_name')
        last_name=postData.get('last_name')
        email=postData.get('email')
        password=postData.get('password')
        password_confirm=postData.get('password_confirm')
        # birthdate=postData.get('birthdate')
        
        EMAIL_REGEX = re.compile(r'^[a-zA-Z0-9.+_-]+@[a-zA-Z0-9._-]+\.[a-zA-Z]+$')
        
        if len(first_name) < 2 :
            errors["first_name"]="First name should be at least 2 chars"
        if len(last_name) < 2 :
            errors["last_name"]="Last name should be at least 2 chars"
        if len(email) == 0:
            errors["email"]="E-mail should be filled "
        else:
            if not EMAIL_REGEX.match(email):
                errors['email'] = "Invalid e-mail address!"
            else:
                if User.objects.filter(email=email).exists() :
                    errors["email"]="E-mail Exists , Try a new one" 
        if len(password) < 8:
            errors["password"]="Password should be at least 8 chars"
        if len(password_confirm) < 8:
            errors["password_confirm"]="Password Confirmation should be at least 8 chars"
        if len(password) >=8 and len(password_confirm) >= 8:
            if not password==password_confirm:
                errors["password"]="Password Mismatch"
        # if birthdate:
        #     format_code ="%Y-%m-%d"
        #     birthDate_datetime_object = datetime.strptime(birthdate, format_code).date()
        #     today = datetime.now().date()
        #     if  birthDate_datetime_object > today:
        #         errors["birthdate"]="Birthdate should be before current date"
        #     else:
        #         if not check_age(birthdate):
        #             errors["birthdate"]="you are under age ( 13 years)"
        # else:
        #     errors["birthdate"]="Birthdate should be filled"
        return errors
    
    def login_validator(self,postData):
        # print("MMMMM login validator")
        # print("models.py postData")
        # print(postData)
        errors={}
        # retrieve data from passed request.POST(postData)
        email=postData.get('log_email')
        password=postData.get('log_password')
        
        EMAIL_REGEX = re.compile(r'^[a-zA-Z0-9.+_-]+@[a-zA-Z0-9._-]+\.[a-zA-Z]+$')
        
        if len(email) == 0:
            errors["log_email"]="E-mail should be filled "
        else:
            if not EMAIL_REGEX.match(email):
                errors['log_email'] = "Invalid e-mail address!" 
        if len(password) < 8:
            errors["log_password"]="Password should be at least 8 chars"
        if EMAIL_REGEX.match(email) and len(password) >= 8:
            if not validate_login(postData):
                errors['log_email'] = "Invalid Credentials!"
        return errors
# Create your models here.
class User(models.Model):
    first_name=models.CharField(50)
    last_name=models.CharField(50)
    email=models.CharField(50)
    password=models.CharField(255)
    # birthdate=models.DateTimeField()
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    objects=User_Manager()

    
def add_user(form):
    # print("MMMMMMMMMMMMMMMMM test adding new user")
    pass_hash=bcrypt.hashpw(form['password'].encode(),bcrypt.gensalt()).decode()
    # print("MMMMMMMMMM password hash ")
    # print(pass_hash)
    new_show=User.objects.create(
                                first_name=form['first_name'],
                                last_name=form['last_name'],
                                email=form['email'],
                                password=pass_hash,
                                # birthdate=form['birthdate'],
    )
# method to check login credential are matching  
def validate_login(form):
    user=User.objects.filter(email=form['log_email'])
    if user:
        logged_user=user[0]
        email=logged_user.email
        password=logged_user.password
        form_pass=form['log_password']
        if bcrypt.checkpw(form_pass.encode(),password.encode()):
            # print("VVVVVV validate_login returns True , matching passwords ")
            return True
        else:
            # print("VVVVVV validate_login returns False , not matching passwords ")
            return False
# Create your models here.
class Book_Manager(models.Manager):
    def create_new_book_validator(self,postData):
        # print("MMMMM create_new_book_validator ")
        # print("models.py postData")
        # print(postData)
        errors={}
        # retrieve data from passed request.POST(postData)
        title=postData.get('title')
        desc=postData.get('desc')
        
        if len(title) == 0 :
            errors["title"]="Title should be filled"
        else:
            if Book.objects.filter(title=title).exists() :
                errors["title"]="Book title exists , Try a new one" 
        if len(desc) < 5 :
            errors["desc"]="Description should be at least 5 chars"
        return errors
    def update_book_validator(self,postData):
        # print("MMMMM create_new_book_validator ")
        # print("models.py postData")
        # print(postData)
        errors={}
        # retrieve data from passed request.POST(postData)
        book_id=postData.get('id')
        new_title=postData.get('title')
        new_desc=postData.get('desc')
        
        if len(new_title) == 0 :
            errors["title"]="Title should be filled"
        else:
            previous_title=Book.objects.get(id=book_id).title
            if Book.objects.filter(title=new_title).exclude(title=previous_title).exists():
                errors["title"]="Book title exists , Try a new one" 
        if len(new_desc) < 5 :
            errors["desc"]="Description should be at least 5 chars"
        return errors
# Create your models here.
class Book(models.Model):
    title=models.CharField(255)
    desc=models.TextField()
    uploaded_by=models.ForeignKey(User,related_name="uploaded_books",on_delete=models.CASCADE)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    objects=Book_Manager()

    
def add_book(form):
    uploader=User.objects.get(id=form['user_id'])
    new_book=Book.objects.create(
                                title=form['title'],
                                desc=form['desc'],
                                uploaded_by=uploader
                        
    )
    # new_book.favored_users.add(uploader)
    # or
    # uploader.favorited_books.add(new_book)
    Favorites.objects.create(user=uploader,book=new_book)
def update_book(form,logged_in_user_id):
    # print("MMMMM update_book")
    book_list=Book.objects.filter(id=form.get('id'))
    book=book_list[0]
    # print(book.uploaded_by.id)
    if logged_in_user_id == book.uploaded_by.id:
        book.desc=form.get('desc')
        book.title=form.get('title')
        book.save()
        
def delete_book(form,logged_in_user_id):
    # print("MMMMM delete_book")
    book_list=Book.objects.filter(id=form.get('id'))
    book=book_list[0]
    # print(book.uploaded_by.id)
    if logged_in_user_id == book.uploaded_by.id:
        book.delete()
        
def all_books_list():
        return Book.objects.all().order_by("title")
# Create your models here.
class Favorites(models.Model):
    user=models.ForeignKey(User,related_name="favorite_books",on_delete=models.CASCADE)
    book=models.ForeignKey(Book,related_name="favorited_by",on_delete=models.CASCADE)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    class Meta:
        # Ensures a user can only mark a specific book as favorite  ( once )
        unique_together = ('user_id', 'book_id')

def add_to_favorites(book_id,user_id):
    # user=User.objects.get(id=user_id)
    # book=Book.objects.get(id=book_id)
    # fav=Favorites.objects.get(user=user,book=book)
    fav=Favorites.objects.create(user_id=user_id,book_id=book_id)
    
def un_favorite_book(book_id,user_id):
    # user=User.objects.get(id=user_id)
    # book=Book.objects.get(id=book_id)
    # fav=Favorites.objects.get(user=user,book=book)
    fav=Favorites.objects.get(user_id=user_id,book_id=book_id)
    fav.delete()
    

