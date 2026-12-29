from Pages.registration_page import Registration

def test_registration(page):
    registration = Registration(page)
    registration.register()
    registration.fill_register_fields("john", "doe", "john420", "john@420")
    registration.verify_registration()
