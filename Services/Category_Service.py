from models.category import Category

def get_all_category(db):
    return db.query(Category).all()


def CreateCategory(db,categorydata):
    cate=Category(
        name=categorydata.name
    )
    db.add(cate)
    db.commit()
    db.refresh(cate)
    return cate
