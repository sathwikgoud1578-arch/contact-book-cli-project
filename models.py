import json
from abc import ABC, abstractmethod
from datetime import datetime
from pathlib import Path


class Contact(ABC):
    """Base abstract class - defines the template for all contacts"""

    def __init__(self, name: str, phone: str, email: str):
        self.name = name
        self.phone = phone
        self.email = email
        self.created_at = datetime.now().isoformat()

    @abstractmethod
    def display(self) -> str:
        pass

    @abstractmethod
    def to_dict(self) -> dict:
        pass

    @classmethod
    @abstractmethod
    def from_dict(cls, data: dict):
        pass

    def update(self, name=None, phone=None, email=None):
        if name:
            self.name = name
        if phone:
            self.phone = phone
        if email:
            self.email = email


class PersonalContact(Contact):
    """Subclass for personal contacts - adds birthday and relationship"""

    def __init__(self, name, phone, email, birthday="", relationship=""):
        super().__init__(name, phone, email)
        self.birthday = birthday
        self.relationship = relationship

    def display(self) -> str:
        d = f"[PERSONAL] {self.name}\n"
        d += f"  Phone: {self.phone}\n"
        d += f"  Email: {self.email}\n"
        if self.relationship:
            d += f"  Relationship: {self.relationship}\n"
        if self.birthday:
            d += f"  Birthday: {self.birthday}\n"
        return d

    def to_dict(self) -> dict:
        return {
            "type": "PersonalContact",
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "birthday": self.birthday,
            "relationship": self.relationship,
            "created_at": self.created_at
        }

    @classmethod
    def from_dict(cls, data):
        c = cls(data["name"], data["phone"], data["email"],
                data.get("birthday", ""), data.get("relationship", ""))
        c.created_at = data.get("created_at", c.created_at)
        return c


class BusinessContact(Contact):
    """Subclass for business contacts - adds company and job title"""

    def __init__(self, name, phone, email, company="", job_title=""):
        super().__init__(name, phone, email)
        self.company = company
        self.job_title = job_title

    def display(self) -> str:
        d = f"[BUSINESS] {self.name}\n"
        d += f"  Phone: {self.phone}\n"
        d += f"  Email: {self.email}\n"
        if self.company:
            d += f"  Company: {self.company}\n"
        if self.job_title:
            d += f"  Job Title: {self.job_title}\n"
        return d

    def to_dict(self) -> dict:
        return {
            "type": "BusinessContact",
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "company": self.company,
            "job_title": self.job_title,
            "created_at": self.created_at
        }

    @classmethod
    def from_dict(cls, data):
        c = cls(data["name"], data["phone"], data["email"],
                data.get("company", ""), data.get("job_title", ""))
        c.created_at = data.get("created_at", c.created_at)
        return c


class ContactBook:
    """Manages all contacts + file saving/loading"""

    def __init__(self, file_path="contacts.json"):
        self.file_path = Path(file_path)
        self.contacts = {}
        self.load()

    def add(self, contact: Contact) -> bool:
        if contact.name in self.contacts:
            return False
        self.contacts[contact.name] = contact
        self.save()
        return True

    def delete(self, name: str) -> bool:
        if name in self.contacts:
            del self.contacts[name]
            self.save()
            return True
        return False

    def get(self, name: str):
        return self.contacts.get(name)

    def search(self, query: str) -> list:
        query = query.lower()
        return [c for c in self.contacts.values()
                if query in c.name.lower() or query in c.email.lower()]

    def all_contacts(self) -> list:
        return sorted(self.contacts.values(), key=lambda c: c.name)

    def count(self) -> int:
        return len(self.contacts)

    def save(self):
        data = {name: c.to_dict() for name, c in self.contacts.items()}
        with open(self.file_path, "w") as f:
            json.dump(data, f, indent=2)

    def load(self):
        if not self.file_path.exists():
            return
        try:
            with open(self.file_path) as f:
                data = json.load(f)
            for name, d in data.items():
                if d["type"] == "PersonalContact":
                    self.contacts[name] = PersonalContact.from_dict(d)
                elif d["type"] == "BusinessContact":
                    self.contacts[name] = BusinessContact.from_dict(d)
        except Exception:
            self.contacts = {}