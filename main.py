from flask import Flask, render_template, abort

app = Flask(__name__)
import sqlite3

@app.route('/')
def index():
    return render_template('home.html', page_title='HOME')


# about route - called by ABOUT in the nav bar and returning information about the site
@app.route('/about')
def about():
    return render_template('about.html', page_title='ABOUT')


#List alll the pizzas in alphabetical order
#eventually link each one to a details page
@app.route('/all_pizzas')
def all_pizzas():
    #changed from all_pizzas to all_issues
    conn = sqlite3.connect('pizza.db')
    cur = conn.cursor()
    # **** i will need to update this to match the tables and field names of my database
    cur.execute('SELECT id, name FROM Pizza ORDER BY name ASC;')
    # this mean select the primary id from the pizza table sort by name a-z
    #fetchall returns a list of results
    pizzas = cur.fetchall()
    print(pizzas)  #debug
    conn.close()  #Be a tidy kiwi
    return render_template('all_pizzas.html',
                           page_title='ALL PIZZAS',
                           pizzas=pizzas)


#display the details of one pizza
@app.route('/pizza/<int:id>')
def pizza(id):
    conn = sqlite3.connect('pizza.db')
    cur = conn.cursor()
    cur.execute('SELECT * FROM Pizza WHERE id=?;', (id, ))
    #fetch one returns a tuple containng the result, or NONE!
    pizza = cur.fetchone()
    photo = pizza[4] #5th column in the pizza table
    cur.execute(
        'SELECT name FROM TOPPING WHERE id IN (SELECT topping_id FROM PizzaTopping WHERE pizza_id=?)',
        (id, ))
    )
    toppings = cur.fetchall()
    print(pizza, toppings, photo)  #debug
    #how do we handle an empty NONE result here? Could end badly....
    conn.close()
    if pizza is None:
        abort(404)
    title = pizza[1].upper() + ' PIZZA'
    return render_template('pizza.html', 
                           page_title=title, 
                           pizza=pizza,
                           toppings=toppings,
                           photo=photo)

#handle 404 errors
@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html")

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
