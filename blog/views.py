from django.http import HttpResponse


def post_list(request):
    """/blog/ - list of all blog posts."""
    print("Displaying the list of all blog posts")
    return HttpResponse("Displaying the list of all blog posts")


def posts_by_year(request, year):
    """/blog/<int:year>/ - posts published in a specific year."""
    print(f"year = {year}")
    return HttpResponse(f"Blog posts published in year: {year}")


def posts_by_month(request, year, month):
    """/blog/<int:year>/<int:month>/ - posts published in a year and month."""
    print(f"year = {year}, month = {month}")
    return HttpResponse(f"Blog posts published in year: {year}, month: {month}")


def post_detail(request, slug):
    """/blog/<slug:slug>/ - details of a post identified by its slug."""
    print(f"slug = {slug}")
    return HttpResponse(f"Details of blog post with slug: {slug}")
