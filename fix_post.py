from sqlalchemy.orm import Session
from database import engine
import models

with Session(engine) as db:
    post = db.get(models.Post, 2)

    # Use 1 or 2 depending on who actually owns this post.
    user = db.get(models.User, 1)

    if post is None:
        raise ValueError("Post not found")

    if user is None:
        raise ValueError("User not found")

    post.user_id = user.id

    db.commit()

    print("Updated post:", post.id, "User:", post.user_id)
