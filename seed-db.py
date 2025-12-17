from app import app, db, Task

with app.app_context():
    db.drop_all()
    db.create_all()

    tasks = [
        Task(
            task='Attend Global Entry appointment',
            assigned='Zach',
            completed=False,

        ),

        Task(
            task='Finish Christmas shopping',
            assigned='Zach',
            completed=False
        ),

        Task(
            task='Complete Responsive Web Design certification',
            assigned='Zach',
            completed=True
        ),
        Task(
            task='Learn flask + Web APIs',
            assigned='Zach',
            completed=False
        )
    ]


    db.session.add_all(tasks)

    db.session.commit()

    print("Database seeded with tasks.")