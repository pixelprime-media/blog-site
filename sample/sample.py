from app import app, db, Project, Actor, BlogPost

with app.app_context():

    # Projects
    project1 = Project(
        title="Shadow Legacy",
        description="A futuristic sci-fi thriller.",
        image="https://via.placeholder.com/600x400"
    )

    project2 = Project(
        title="Broken Empire",
        description="An action drama film.",
        image="https://via.placeholder.com/600x400"
    )

    # Actors
    actor1 = Actor(
        name="John Carter",
        bio="Award-winning actor known for action films.",
        image="https://via.placeholder.com/400x400"
    )

    actor2 = Actor(
        name="Emma Stonefield",
        bio="Popular actress in thriller productions.",
        image="https://via.placeholder.com/400x400"
    )

    # Blog Posts
    post1 = BlogPost(
        title="Production Begins",
        content="Filming officially starts next month."
    )

    post2 = BlogPost(
        title="Casting Announcement",
        content="New actors join the studio project."
    )

    db.session.add_all([
        project1,
        project2,
        actor1,
        actor2,
        post1,
        post2
    ])

    db.session.commit()

    print("Sample data inserted successfully.")