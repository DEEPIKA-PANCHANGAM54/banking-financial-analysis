class Customer():
    def __init__(self,customer_id,name,email,phone):
        self.customer_id=customer_id
        self.name=name
        self.email=email
        self.phone=phone
    def display(self):
        print("Customer_Id:",self.customer_id)
        print("Name:",self.name)
        print("Email:",self.email)
        print("Phone:",self.phone)
        
    @classmethod
    def from_dict(cls, data):
        return cls(
            data["customer_id"],
            data["name"],
            data["email"],
            data["phone"]
        )

    @staticmethod
    def validate_email(email):
        return "@" in email

    def __str__(self):
        return f"{self.customer_id} - {self.name}"

    def __repr__(self):
        return f"Customer({self.customer_id}, {self.name})"