from django.shortcuts import render,redirect,HttpResponse
from .models import *
from . import models
from .models import User
from django.contrib import messages


# Create your views here.
def index(request):
    return render(request,"index.html")

def sign_in_up_meth(request):
    if request.POST['which_form'] == 'sign_up':
        # print("view.py create show method, request.POST :")
        # print(request.POST)
        errors=User.objects.create_new_user_validator(request.POST)
        if len(errors) > 0:
            for key,value in errors.items():
                messages.error(request,value)
            # save previous data input in session to display them in directed page
            request.session['first_name']=request.POST['first_name']
            request.session['last_name']=request.POST['last_name']
            request.session['email']=request.POST['email']
            request.session['password']=request.POST['password']
            request.session['password_confirm']=request.POST['password_confirm']
            request.session['birthdate']=request.POST['birthdate']
        else:
            add_user(request.POST)
            # delete data from session
            if 'first_name' in request.session:
                del request.session['first_name']
            if 'last_name' in request.session:
                del request.session['last_name']
            if 'email' in request.session:
                del request.session['email']
            if 'password' in request.session:
                del request.session['password']
            if 'password_confirm' in request.session:
                del request.session['password_confirm']
            if 'birthdate' in request.session:
                del request.session['birthdate']
            request.session.modified = True
        return redirect('/')

    if request.POST['which_form'] == 'sign_in':
        # print("VVVVV login_meth started")
        errors=User.objects.login_validator(request.POST)
        if len(errors) > 0:
            # print("VVVVV login_meth find errors() ")
            for key,value in errors.items():
                messages.error(request,value)
            # save previous data input in session to display them in directed page
            request.session['log_email']=request.POST['log_email']
            request.session['log_password']=request.POST['log_password']
            # print("VVVVV session of log_email and log_password ")
            # print(request.session['log_email'])
            # print(request.session['log_password'])
        else:
            # print("VVVVV login_meth NOOOOO errors()")
            # extra addition , no need ask about this point
            if models.validate_login(request.POST):
                user=User.objects.filter(email=request.POST['log_email'])
                if user:
                    logged_user=user[0]
                    request.session['logged']=True
                    request.session['logged_in_user_first_name']=logged_user.first_name
                    request.session['logged_in_user_id']=logged_user.id
                    # delete data from session
                    if 'log_email' in request.session:
                        del request.session['log_email']
                    if 'log_password' in request.session:
                        del request.session['log_password']
                    request.session.modified = True
                    # print("VVVVV session['logged'] , and  session['logged_in_user']  values")
                    # print(request.session['logged'])
                    # print(request.session['logged_in_user'])
                return redirect('/books')
        return redirect('/')
        
def books_meth(request):
    # print("VVVVV inside success_meth")
    # print("request.session.get('logged'")
    # print(request.session.get('logged'))
    # delete email and password from session
    if request.session.get('logged'):
        if 'log_email' in request.session:
            del request.session['log_email']
        if 'log_password' in request.session:
            del request.session['log_password']
        request.session.modified = True
        if request.method=="POST":
            errors=Book.objects.create_new_book_validator(request.POST)
            if len(errors) > 0:
                for key,value in errors.items():
                    messages.error(request,value)
                # save previous data input in session to display them in the directed page
                request.session['title']=request.POST['title']
                request.session['desc']=request.POST['desc']
            # if no errors and form validated successfully, we submit form
            else:
                add_book(request.POST)
                # delete data of new book from session after adding new book
                if 'title' in request.session:
                    del request.session['title']
                if 'desc' in request.session:
                    del request.session['desc']
                if 'user_id' in request.session:
                    del request.session['user_id']
                request.session.modified = True
            return redirect('/books')
        # if GET request
        else:
            all_books_new_list=[]
            
            for book in all_books_list():
                book_dictinary={"id":book.id,
                                "title":book.title,
                                "uploader":book.uploaded_by.first_name+' '+book.uploaded_by.last_name}
                flag=0
                for item in book.favorited_by.all():
                    if item.user.id==request.session.get('logged_in_user_id'):
                        # print(f"{item.user.first_name} {item.user.last_name}, {item.book.title}")
                        flag=1
                if flag==0:
                    # print("add to favorites")
                    book_dictinary['is_favorited_by_logged_in_user']=0
                else:
                    # print("this is one of your favorited by you")
                    book_dictinary['is_favorited_by_logged_in_user']=1
                all_books_new_list.append(book_dictinary)
                    
            context={
                    "user_name": request.session.get('logged_in_user'),
                    "all_books_new_list": all_books_new_list
                }
            return render(request,'books.html',context)
    else:
        return redirect('/')
def book_details_meth(request,id):
    # delete email and password from session
    if request.session.get('logged'):
        if 'log_email' in request.session:
            del request.session['log_email']
        if 'log_password' in request.session:
            del request.session['log_password']
        request.session.modified = True
        # print("VVVVV get request method on book details page")
        books=Book.objects.filter(id=id)
        book=books[0]
        logged_in_user_favorited_this_book=Favorites.objects.filter(book=book.id,user=request.session.get('logged_in_user_id')).exists()
        # print(f"logged_in_user_favorited_this_book::: {logged_in_user_favorited_this_book}")
        # for item in book.favorited_by.all():
        #     print(item.user.first_name)
        context={
                "user_name": request.session.get('logged_in_user'),
                "book":book,
                "logged_in_user_favorited_this_book":logged_in_user_favorited_this_book
            }  
        return render(request,'book.html',context)
    else:
        return redirect('/')
def update_book_meth(request):
    # print(f"VVVVV update_book_meth ")
    if request.session.get('logged'):
        book_id=request.POST['id']
        # print(f"VVVVV update_book_meth ,user is logged in")
        # print(f"VVVVV update_book_meth ,user is logged in id ({ request.session.get('logged_in_user_id')}) ,and uploader is: {request.POST['uploader']}")
        errors=Book.objects.update_book_validator(request.POST)
        if len(errors) > 0:
            for key,value in errors.items():
                messages.error(request,value)
            # save previous data input in session to display them in the directed page
            request.session['title']=request.POST.get('title')
            request.session['desc']=request.POST.get('desc')
            # print("VVVVV update book meth ")
            # print(f"request.POST.get('title') :{request.POST.get('title')} ")
            # print(f"request.POST.get('desc') : {request.POST.get('desc')} ")
        # if no errors and form validated successfully, we submit form
        else:
            # print(type(request.session.get('logged_in_user_id')))
            # print(type(request.POST['uploader']))
            if request.session.get('logged_in_user_id') == int(request.POST['uploader']):
                # print(f"VVVVV update_book_meth allowed changing")
                update_book(request.POST,request.session.get('logged_in_user_id'))
                if 'title' in request.session:
                    del request.session['title']
                if 'desc' in request.session:
                    del request.session['desc']
                request.session.modified = True
        return redirect(f"/books/{book_id}")
    else:
        return redirect('/')

def delete_book_meth(request):
    # print(f"VVVVV delete_book_meth ")
    if request.session.get('logged'):
        # print(f"VVVVV delete_book_meth ,user is logged in")
        # print(f"VVVVV update_bdelete_book_meth ,user is logged in id ({ request.session.get('logged_in_user_id')}) ,and uploader is: {request.POST['uploader']}")
        book_id=request.POST['id']
        # print(type(request.session.get('logged_in_user_id')))
        # print(type(request.POST['uploader']))
        if request.session.get('logged_in_user_id') == int(request.POST['uploader']):
            # print(f"VVVVV delete_book_meth allowed changing")
            delete_book(request.POST,request.session.get('logged_in_user_id'))
        return redirect(f"/books")
    else:
        return redirect('/')

def add_to_favorites_meth(request,book_id,user_id,source):
    # print("VVVVV FFFFavorite  book methode")
    # print(book_id)
    # print(user_id)
    # print(source)
    add_to_favorites(book_id,user_id)
    if source == 'books':
        return redirect(f"/books")
    else:
        return redirect(f"/books/{book_id}")
    
def un_favorite_meth(request,book_id,user_id):
    # print("VVVVV UUUUnfavorite  book methode")
    # print(book_id)
    # print(user_id)
    un_favorite_book(book_id,user_id)
    return redirect(f"/books/{book_id}")
    
def logout_meth(request):
    # delete data from session
    if 'logged' in request.session:
        del request.session['logged']
    if 'logged_in_user_first_name' in request.session:
        del request.session['logged_in_user_first_name']
    if 'logged_in_user_id' in request.session:
        del request.session['logged_in_user_id']
    request.session.modified = True
    return redirect('/')