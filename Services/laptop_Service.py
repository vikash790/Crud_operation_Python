from models.laptop import Laptop

def get_all_laptops(db):
    return db.query(Laptop).all()


def get_laptop_by_id(db,laptop_id):
    return db.query(Laptop).filter(Laptop.id==laptop_id).first()


def create_laptop(db,laptop_data):
    laptop=Laptop(
        name=laptop_data.name,
        price=laptop_data.price,
        category_id=laptop_data.category_id
        

    )
    db.add(laptop)
    db.commit()
    db.refresh(laptop)
    return laptop


def upadate_laptop(db,laptop_data,laptop_id):
    laptop=db.query(Laptop).filter(Laptop.id==laptop_id).first()
    if not laptop:
        return None
    laptop.name=laptop_data.name,
    laptop.price=laptop_data.price
    db.commit()
    db.refresh(laptop)
    return laptop

def delete_laptop(db,laptop_id):
    laptop=db.query(Laptop).filter(Laptop.id==laptop_id).first()
    if not laptop:
        return False
    db.delete(laptop)
    db.commit()

    return True

# laptop_service.py

def get_all_laptops_with_category(db):

    laptops = db.query(Laptop).all()

    result = []

    for laptop in laptops:

        result.append({
            "id": laptop.id,
            "name": laptop.name,
            "price": laptop.price,
            "category": laptop.category.name if laptop.category else "No Category"
        })

    return result