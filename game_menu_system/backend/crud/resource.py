from sqlalchemy.orm import Session
from .. import models, schemas
from typing import List, Optional

class ResourceCRUD:
    def get_resource(self, db: Session, resource_id: int) -> Optional[models.Resource]:
        return db.query(models.Resource).filter(models.Resource.id == resource_id).first()

    def get_resources(self, db: Session, owner_id: Optional[int] = None, skip: int = 0, limit: int = 100) -> List[models.Resource]:
        query = db.query(models.Resource)
        if owner_id:
            query = query.filter(models.Resource.owner_id == owner_id)
        return query.offset(skip).limit(limit).all()

    def create_resource(self, db: Session, resource: schemas.ResourceCreate) -> models.Resource:
        db_resource = models.Resource(**resource.dict())
        db.add(db_resource)
        db.commit()
        db.refresh(db_resource)
        return db_resource

    def update_resource(self, db: Session, resource_id: int, resource: schemas.ResourceUpdate) -> Optional[models.Resource]:
        db_resource = self.get_resource(db, resource_id)
        if db_resource:
            update_data = resource.dict(exclude_unset=True)
            # 自动版本递增
            update_data["version"] = db_resource.version + 1
            for field, value in update_data.items():
                setattr(db_resource, field, value)
            db.commit()
            db.refresh(db_resource)
        return db_resource

    def delete_resource(self, db: Session, resource_id: int) -> Optional[models.Resource]:
        db_resource = self.get_resource(db, resource_id)
        if db_resource:
            db.delete(db_resource)
            db.commit()
        return db_resource

    def get_resource_access(self, db: Session, access_id: int) -> Optional[models.ResourceAccess]:
        return db.query(models.ResourceAccess).filter(models.ResourceAccess.id == access_id).first()

    def create_resource_access(self, db: Session, resource_id: int, user_id: int, can_read: bool = True, can_write: bool = False) -> models.ResourceAccess:
        db_access = models.ResourceAccess(
            resource_id=resource_id,
            user_id=user_id,
            can_read=can_read,
            can_write=can_write
        )
        db.add(db_access)
        db.commit()
        db.refresh(db_access)
        return db_access

    def delete_resource_access(self, db: Session, access_id: int) -> Optional[models.ResourceAccess]:
        db_access = self.get_resource_access(db, access_id)
        if db_access:
            db.delete(db_access)
            db.commit()
        return db_access

resource = ResourceCRUD()
