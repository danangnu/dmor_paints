from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

def dashboard(request):
    tiles = [
        {"title": "Department", "icon": "img/department.png", "url": "#"},
        {"title": "Designation", "icon": "img/designation.png", "url": "#"},
        {"title": "Employee Master", "icon": "img/employee.png", "url": "#"},
        {"title": "Unit Master", "icon": "img/unit.png", "url": "#"},
        {"title": "Master Product", "icon": "img/master_product.png", "url": "#"},
        {"title": "Product Master", "icon": "img/product_master.png", "url": "#"},
        {"title": "Terms and Conditions", "icon": "img/terms.png", "url": "#"},
        {"title": "ADD NEW CUSTOMER", "icon": "img/customer.png", "url": "#"},
        {"title": "Product BOM", "icon": "img/bom.png", "url": "#"},
        {"title": "PRODUCT DEVELOPMENT FORM", "icon": "img/dev_form.png", "url": "#"},
    ]
    return render(request, "masters/dashboard.html", {"tiles": tiles})
