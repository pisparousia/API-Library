import asyncio
from typing import List, Dict, Any

# Simulated Database using lists and dictionaries
books_db: List[Dict[str, Any]] = [
    {"book_id": "1", "title": "Introduction to OOP", "author": "John Doe", "category": "Computer Science", "available": True},
    {"book_id": "2", "title": "Data Structures", "author": "Jane Smith", "category": "Computer Science", "available": True},
]

users_db: List[Dict[str, Any]] = [
    {"user_id": "U101", "name": "Alice Brown", "borrowed_books": []},
]

# 1. Borrow Endpoint Simulation
async def borrow_book(user_id: str, book_id: str) -> Dict[str, Any]:
    print(f"[API] Processing request to borrow book {book_id} for user {user_id}...")
    await asyncio.sleep(2) # Simulating network latency or database I/O
    
    # Find user and book
    user = next((u for u in users_db if u["user_id"] == user_id), None)
    book = next((b for b in books_db if b["book_id"] == book_id), None)
    
    if not user:
        return {"status": "error", "message": "User not found"}
    if not book:
        return {"status": "error", "message": "Book not found"}
    if not book["available"]:
        return {"status": "error", "message": "Book is already borrowed"}
    
    # Process borrow
    book["available"] = False
    user["borrowed_books"].append(book_id)
    
    return {
        "status": "success",
        "message": f"Book '{book['title']}' borrowed successfully.",
        "user_id": user_id,
        "book_id": book_id
    }

# 2. Return Endpoint Simulation
async def return_book(user_id: str, book_id: str) -> Dict[str, Any]:
    print(f"[API] Processing request to return book {book_id} for user {user_id}...")
    await asyncio.sleep(1.5) # Simulating processing delay
    
    user = next((u for u in users_db if u["user_id"] == user_id), None)
    book = next((b for b in books_db if b["book_id"] == book_id), None)
    
    if not user:
        return {"status": "error", "message": "User not found"}
    if not book:
        return {"status": "error", "message": "Book not found"}
    if book["available"]:
        return {"status": "error", "message": "Book was not borrowed"}
        
    # Process return
    book["available"] = True
    if book_id in user["borrowed_books"]:
        user["borrowed_books"].remove(book_id)
        
    return {
        "status": "success",
        "message": f"Book '{book['title']}' returned successfully.",
        "fine_due": 0.00
    }

# Main async function to simulate concurrent requests
async def main() -> None:
    print("--- Simulating Multiple Users Accessing System Simultaneously ---")
    result1, result2 = await asyncio.gather(
        borrow_book("U101", "1"),
        return_book("U101", "2")  # Simulating a return at the same time
    )
    print("\nEndpoint 1 Result:", result1)
    print("\nEndpoint 2 Result:", result2)

if __name__ == "__main__":
    asyncio.run(main())