from app import app, db, Task

with app.app_context():

    task1 = Task(
        task='Attend Global Entry appointment',
        assigned='Zach'
    )

    task2 = Task(
        task='Finish Christmas shopping',
        assigned='Zach'
    )

    task3 = Task(
        task='Complete Responsive Web Design certification',
        assigned='Zach'
    )


    db.session.add(task1)
    db.session.add(task2)
    db.session.add(task3)

    db.session.commit()

    print("Database seeded with tasks.")