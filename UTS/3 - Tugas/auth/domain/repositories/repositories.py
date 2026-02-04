from abc import ABC, abstractmethod
from auth.domain.entities.entities import User, UserAccount, Biodata

class BaseRepository(ABC):
    @abstractmethod
    def add(self, entity): pass

    @abstractmethod
    def update(self, entity): pass
    
    @abstractmethod
    def delete_by_id(self, id: str): pass
    
    @abstractmethod
    def get_all(self): pass
    
    @abstractmethod
    def get_by_id(self, id: str): pass

class UserRepository(BaseRepository):
    @abstractmethod
    def create(self, user: User) -> User:
        raise NotImplementedError
    
    @abstractmethod
    def update(self, user: User) -> User:
        raise NotImplementedError
    
    @abstractmethod
    def delete(self, id: str) -> None:
        raise NotImplementedError
    
    @abstractmethod
    def get_by_id(self, id: str) -> User:
        raise NotImplementedError
    
    @abstractmethod
    def get_by_username(self, username: str) -> User:
        raise NotImplementedError
    
class UserAccountRepository(BaseRepository):

    @abstractmethod
    def get_by_username(self, username: str) -> UserAccount | None:
        pass
    
    @abstractmethod
    def get_dosen(self) -> list[UserAccount] | None: 
        pass

    @abstractmethod
    def get_mahasiswa(self) -> list[UserAccount] | None: 
        pass
    
    @abstractmethod
    def get_registered(self) -> list[UserAccount] | None: 
        pass

    @abstractmethod
    def update_username(self, entity): 
        pass
    
    @abstractmethod
    def update_password(self, entity): 
        pass
    
    @abstractmethod
    def update_status(self, entity): 
        pass

class BiodataRepository(BaseRepository):

    @abstractmethod
    def get_by_id_user(self, id_user: str) -> Biodata | None:
        pass
    
    @abstractmethod
    def delete_by_id_user(self, id_user: str): pass