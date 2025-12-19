import os
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'moviereview.settings')

import django
django.setup()

from reviews.models import Review

reviews = Review.objects.select_related('movie').all().order_by('id')
if not reviews:
    print('No reviews found.')
else:
    for r in reviews:
        print(f"ID: {r.pk} | Movie: {r.movie.title} | Author: {r.author} | Rating: {r.rating} | Created: {r.created_at}")
        print(f"  Comment: {r.comment[:200].replace('\n',' ') if r.comment else ''}")
        print('-' * 80)
