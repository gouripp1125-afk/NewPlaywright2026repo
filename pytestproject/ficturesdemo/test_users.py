#@pytest.fixture()
def setUp():
    print("Launch Browser and Navigate Application URL and Login into the Application")
    yield
    print("Logout from the Application and Close Browser")
 
 
def test_create_user(setUp):
    print("The user demoUser1 has created successfully!!")
 
def test_modify_user(setUp):
    print("The user demoUser1 has modified successfully!!")
 
def test_delete_user(setUp):
    print("The user demoUser1 has deleted successfully!!")