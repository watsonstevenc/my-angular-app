import { Component, signal, inject, OnInit } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { HttpClient } from '@angular/common/http';

interface Book {
  id: number;
  title: string;
  author: string;
}

@Component({
  selector: 'app-root',
  imports: [FormsModule],
  templateUrl: './app.html',
  styleUrl: './app.css'
})
export class App implements OnInit {
  private http = inject(HttpClient);
  private apiUrl = 'https://book-app-backend-8wvr.onrender.com/api/books';

  books = signal<Book[]>([]);
  newTitle = '';
  newAuthor = '';

  ngOnInit() {
    this.loadBooks();
  }

  loadBooks() {
    this.http.get<Book[]>(this.apiUrl).subscribe(books => {
      this.books.set(books);
    });
  }

  addBook() {
    if (!this.newTitle || !this.newAuthor) return;
    this.http.post(this.apiUrl, { title: this.newTitle, author: this.newAuthor }).subscribe(() => {
      this.newTitle = '';
      this.newAuthor = '';
      this.loadBooks();
    });
  }

  deleteBook(id: number) {
    this.http.delete(`${this.apiUrl}/${id}`).subscribe(() => {
      this.loadBooks();
    });
  }
}
