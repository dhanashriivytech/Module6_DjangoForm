from django.shortcuts import render

# Process the student information form
def student_form(request):

    if request.method == "POST":

        # Collect student information
        name = request.POST.get("name", "").strip()
        student_id = request.POST.get("student_id", "").strip()
        major = request.POST.get("major")
        standing = request.POST.get("standing")
        languages = request.POST.getlist("languages")
        graduation = request.POST.get("graduation")
        comments = request.POST.get("comments")

        # Validate required fields
        if not name or not student_id:
            return render(request, "student_form.html", {
                "error": "Student Name and Student ID are required."
            })

        # Display student information
        student = {
            "name": name,
            "student_id": student_id,
            "major": major,
            "standing": standing,
            "languages": languages,
            "graduation": graduation,
            "comments": comments
        }

        return render(request, "results.html", student)

    return render(request, "student_form.html")