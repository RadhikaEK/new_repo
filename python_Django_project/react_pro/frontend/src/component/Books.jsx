// import React from 'react'
// import { useState,useEffect } from 'react'
// import axios from 'axios'

// function Books() {
//     const [book,setBook]=useState([]);
//     useEffect(()=>{
//         axios.get('http://127.0.0.1:8000/books/')
//         .then(res=> setBook(res.data))
//         .catch(err=> console.error(err));

//     },[]);
//   return (
//     <div>
//         <h2>Book List </h2>
//         {book.map(book =>(
//             <div key={book.id}>
//                 <h3>{book.title}</h3>
//                 <h3>{book.author}</h3>
//             </div>
//         ))}
      
//     </div>
//   )
// }

// export default Books

import React, { useState, useEffect } from 'react'
import axios from 'axios'
import './Books.css'      // <-- Add CSS

function Books() {
    const [book, setBook] = useState([]);

    useEffect(() => {
        axios.get('http://127.0.0.1:8000/books/')
            .then(res => setBook(res.data))
            .catch(err => console.error(err));
    }, []);

    return (
        <div className="container">
            <h2 className="title">Book List</h2>

            <div className="card-container">
                {book.map(b => (
                    <div className="card" key={b.id}>
                        <h3>{b.title}</h3>
                        <p>{b.author}</p>
                    </div>
                ))}
            </div>
        </div>
    );
}

export default Books;

