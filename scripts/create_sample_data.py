import os
import django
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'moviereview.settings')
django.setup()

from django.contrib.auth import get_user_model
from reviews.models import Movie

User = get_user_model()

username = 'admin'
password = 'adminpass'
email = 'admin@example.com'

if not User.objects.filter(username=username).exists():
    print('Creating superuser:', username)
    User.objects.create_superuser(username=username, email=email, password=password)
else:
    print('Superuser already exists:', username)

sample_movies = [
    {'title': 'The Matrix', 'description': 'A computer hacker learns about the true nature of reality.', 'release_date': '1999-03-31'},
    {'title': 'Inception', 'description': 'A thief steals corporate secrets through dream-sharing technology.', 'release_date': '2010-07-16'},
    {'title': 'Interstellar', 'description': 'Explorers travel through a wormhole in space in an attempt to ensure humanity\'s survival.', 'release_date': '2014-11-07'},
]

for m in sample_movies:
    obj, created = Movie.objects.get_or_create(title=m['title'], defaults={'description': m['description'], 'release_date': m['release_date']})
    if created:
        print('Created movie:', obj.title)
    else:
        print('Movie already exists:', obj.title)

print('Done.')
