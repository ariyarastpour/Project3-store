import pytest
from django.core.exceptions import ValidationError
from website.models import SiteSetting, AboutSetting, ContactSetting, PrivacySetting


@pytest.mark.django_db
def test_site_setting_singleton():
    SiteSetting.objects.create(site_name="Front")
    with pytest.raises(ValidationError):
        SiteSetting.objects.create(site_name="Second")


@pytest.mark.django_db
def test_about_setting_singleton():
    AboutSetting.objects.create()
    with pytest.raises(ValidationError):
        AboutSetting.objects.create()


@pytest.mark.django_db
def test_contact_setting_singleton():
    ContactSetting.objects.create()
    with pytest.raises(ValidationError):
        ContactSetting.objects.create()


@pytest.mark.django_db
def test_privacy_setting_singleton():
    PrivacySetting.objects.create()
    with pytest.raises(ValidationError):
        PrivacySetting.objects.create()


@pytest.mark.django_db
def test_about_setting_get_stats():
    obj = AboutSetting.objects.create(
        stat_1_number="7",
        stat_1_label="سال",
        stat_2_number="",
        stat_2_label="",
        stat_3_number="85%",
        stat_3_label="خوشحال",
        stat_4_number="",
        stat_4_label="",
    )
    stats = obj.get_stats()
    assert len(stats) == 2
    assert stats[0] == {"number": "7", "label": "سال"}
    assert stats[1] == {"number": "85%", "label": "خوشحال"}