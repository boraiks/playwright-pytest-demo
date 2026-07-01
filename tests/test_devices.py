from playwright.sync_api import Page, expect

#API TESTS

def test_list_devices_returns_200(playwright):
    api = playwright.request.new_context()
    response = api.get("http://127.0.0.1:8000/api/devices")
    assert response.status == 200

def test_get_missing_device_returns_404(playwright):
    api = playwright.request.new_context()
    response = api.get("http://127.0.0.1:8000/api/devices/9999")
    assert response.status == 404

def test_update_threshold_valid(playwright):
    api = playwright.request.new_context()
    response = api.post("http://127.0.0.1:8000/api/devices/1/threshold", data={"threshold": 50})
    assert response.status == 200
    assert response.json()["threshold"] == 50

def test_update_threshold_too_high_is_rejected(playwright):
    api = playwright.request.new_context()
    response = api.post("http://127.0.0.1:8000/api/devices/1/threshold", data={"threshold": 150})
    assert response.status == 422

def test_update_threshold_negative_is_rejected(playwright):
    api = playwright.request.new_context()
    response = api.post("http://127.0.0.1:8000/api/devices/1/threshold", data={"threshold":-5})
    assert response.status == 422

#UI TESTS

def test_valid_login_shows_dashboard(page: Page):
    page.goto("http://127.0.0.1:8000/")
    page.get_by_test_id("login-username").fill("operator")
    page.get_by_test_id("login-password").fill("siemens123")
    page.get_by_test_id("login-submit").click()
    expect(page.get_by_test_id("dashboard")).to_be_visible()

def test_invalid_login_shows_error(page: Page):
    page.goto("http://127.0.0.1:8000/")
    page.get_by_test_id("login-username").fill("operator")
    page.get_by_test_id("login-password").fill("wrong")
    page.get_by_test_id("login-submit").click()
    expect(page.get_by_test_id("login-error")).to_be_visible()

#AI TESTS

def test_empty_credentials(page: Page):
    page.goto("http://127.0.0.1:8000/")
    page.get_by_test_id("login-username").fill("")
    page.get_by_test_id("login-password").fill("")
    page.get_by_test_id("login-submit").click()
    expect(page.get_by_test_id("login-error")).to_be_visible()
    expect(page.get_by_test_id("dashboard")).to_have_count(0)