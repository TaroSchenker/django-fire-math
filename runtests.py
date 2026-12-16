import sys
import django
from django.conf import settings
from django.test.utils import get_runner


def main():
    if not settings.configured:
        settings.configure(
            DEBUG=True,
            SECRET_KEY="test-secret-key-django-fire-math",
            INSTALLED_APPS=["django_fire_math"],
            TEMPLATES=[
                {
                    "BACKEND": "django.template.backends.django.DjangoTemplates",
                    "APP_DIRS": True,
                }
            ],
            DATABASES={"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"}},
        )
    django.setup()
    TestRunner = get_runner(settings)
    runner = TestRunner(verbosity=2)
    failures = runner.run_tests(["tests"])
    sys.exit(bool(failures))


if __name__ == "__main__":
    main()
