
from django.core.management.base import BaseCommand
from octofit_tracker.models import User, Team, Activity, Leaderboard, Workout
from datetime import date

class Command(BaseCommand):
    help = 'Populate the octofit_db database with test data'

    def handle(self, *args, **kwargs):
        # Delete existing data
        User.objects.all().delete()
        Team.objects.all().delete()
        Activity.objects.all().delete()
        Leaderboard.objects.all().delete()
        Workout.objects.all().delete()

        # Create Teams
        marvel = Team.objects.create(name='Marvel', description='Marvel superheroes')
        dc = Team.objects.create(name='DC', description='DC superheroes')

        # Create Users (superheroes)
        users = [
            User.objects.create(email='ironman@marvel.com', name='Iron Man', team='Marvel', is_superhero=True),
            User.objects.create(email='cap@marvel.com', name='Captain America', team='Marvel', is_superhero=True),
            User.objects.create(email='spidey@marvel.com', name='Spider-Man', team='Marvel', is_superhero=True),
            User.objects.create(email='batman@dc.com', name='Batman', team='DC', is_superhero=True),
            User.objects.create(email='superman@dc.com', name='Superman', team='DC', is_superhero=True),
            User.objects.create(email='wonderwoman@dc.com', name='Wonder Woman', team='DC', is_superhero=True),
        ]

        # Create Workouts
        workout1 = Workout.objects.create(name='Pushups', description='Upper body strength', suggested_for='All')
        workout2 = Workout.objects.create(name='Running', description='Cardio endurance', suggested_for='All')

        # Create Activities
        Activity.objects.create(user='Iron Man', activity_type='Pushups', duration=30, date=date.today())
        Activity.objects.create(user='Captain America', activity_type='Running', duration=45, date=date.today())
        Activity.objects.create(user='Batman', activity_type='Pushups', duration=20, date=date.today())

        # Create Leaderboard
        Leaderboard.objects.create(team='Marvel', points=100)
        Leaderboard.objects.create(team='DC', points=90)

        self.stdout.write(self.style.SUCCESS('octofit_db populated with test data'))
