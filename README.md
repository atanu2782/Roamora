# Roamora Django + SQLite

## What is fixed
- Django login accepts **username or email**.
- Registration creates a Django User and linked UserProfile, then logs the new user in.
- Registered users and profile data are visible in Django Admin.
- Profile page saves first name, last name, email, phone, address, country, travel preferences, interests and avatar.
- Admin can add, update and delete destinations, tours, blogs, bookings, enquiries and user/profile records through the Django admin.
- Legacy frontend URLs such as `packages/all-packages.html`, `auth/login.html` and `user/profile.html` remain mapped.
- `tours/package-details.html` is also mapped to prevent the previous 404.

## Important: admin and normal-user sessions
Django Admin and the website share the same browser login session. If you are logged in as `admin`, the website profile will correctly show `admin`. To test another user such as `atanu`, first sign out of the website/admin session, then log in with `atanu`.

## Run
```bash
python -m venv env
env\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py check
python manage.py runserver
```

Open:
- Website: `http://127.0.0.1:8000/`
- Admin: `http://127.0.0.1:8000/admin/`

## New migration
This package includes `accounts/migrations/0002_userprofile_preferences.py`. Running `python manage.py migrate` is required so the new profile preference fields are added to SQLite.


## Profile photo workflow

Profile photos are uploaded only from Django Admin:

1. Open `/admin/`.
2. Open **Accounts → User profiles** or open a User and use the inline Roamora profile section.
3. Upload the **Avatar** image and save.
4. The same image appears in both the left account sidebar and the large profile header.

The public profile page does not contain an image upload field or image-edit button.


## Profile photo ownership
The logged-in user uploads or replaces their own profile photo from My Profile. The Django Admin profile forms do not expose the avatar upload field.
