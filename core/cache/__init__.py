

class CacheSystem:
    
    def __init__(self, name: str) -> None:
        self.name = name
        
    
    def read(self) -> str:
        self.delete()
        return
    
    def write(self, data: any) -> None:
        pass
    
    @classmethod
    def delete(self) -> None:
        pass