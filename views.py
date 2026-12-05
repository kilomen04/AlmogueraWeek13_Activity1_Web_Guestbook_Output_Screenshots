from django.shortcuts import render, redirect
from .forms import EntryForm
from .models import Entry


def guestbook(request):
    if request.method == 'POST':
        form = EntryForm(request.POST)    # bound form
        if form.is_valid():               # validate before saving
            form.save()
            return redirect('guestbook')  # prevents resubmit on refresh
    else:
        form = EntryForm()                # unbound (blank) form

    entries = Entry.objects.all()
    return render(request, 'guestbook.html', {'form': form, 'entries': entries})
