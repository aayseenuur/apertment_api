from sqlalchemy.orm import Session
from models.announcement import Announcement
from schemas.announcement import AnnouncementCreate
from datetime import datetime

def create_announcement(db: Session, announcement: AnnouncementCreate, created_by: int):
    db_announcement = Announcement(
        title=announcement.title,
        content=announcement.content,
        created_by=created_by,
        created_at=datetime.utcnow()
    )
    db.add(db_announcement)
    db.commit()
    db.refresh(db_announcement)
    return db_announcement

def get_all_announcements(db: Session):
    return db.query(Announcement).order_by(Announcement.created_at.desc()).all()

def delete_announcement(db: Session, announcement_id: int):
    announcement = db.query(Announcement).filter(Announcement.id == announcement_id).first()
    if not announcement:
        return False
    db.delete(announcement)
    db.commit()
    return True
