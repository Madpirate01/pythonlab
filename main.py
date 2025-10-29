from flask import Flask,request,jsonify


app=Flask(__name__)
app.config['SECRET_KEY']='mysecretkey'
books=[]

@app.route('/add_book',methods=['POST'])
def add_book():
  new_book=request.json
  books.append(new_book)
  return jsonify({"message":"book added","book":new_book}),201

@app.route('/get_books',methods=['GET'])
def get_books():
  return jsonify(books),200
