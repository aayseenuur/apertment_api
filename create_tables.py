from database import Base, engine
import models.user
import models.announcement

Base.metadata.create_all(bind=engine)
print("Tüm tablolar oluşturuldu.")
