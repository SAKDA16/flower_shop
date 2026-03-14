from flask import Flask, render_template, request, redirect, url_for
from flask_mysqldb import MySQL

app = Flask(__name__)

# ตั้งค่าการเชื่อมต่อ MySQL (XAMPP)
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = 'flower_shop'
app.config['MYSQL_CURSORCLASS'] = 'DictCursor'

mysql = MySQL(app)

# หน้าแรก: แสดงรายการสินค้า
@app.route('/')
def index():
    cur = mysql.connection.cursor()
    cur.execute("""
        SELECT p.id, p.name, p.price, s.name as shop_name 
        FROM products p 
        JOIN shops s ON p.shop_id = s.id
    """)
    products = cur.fetchall()
    cur.close()
    return render_template('index.html', products=products)

# หน้าสำหรับเพิ่มข้อมูล
@app.route('/add_page')
def add_page():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM shops")
    shops = cur.fetchall()
    cur.close()
    return render_template('add_product.html', shops=shops)

# หน้าสำหรับลบข้อมูล
@app.route('/manage')
def manage_page():
    cur = mysql.connection.cursor()
    cur.execute("""
        SELECT p.id, p.name, s.name as shop_name 
        FROM products p 
        JOIN shops s ON p.shop_id = s.id
    """)
    products = cur.fetchall()
    cur.close()
    return render_template('manage.html', products=products)

# Logic: เพิ่มร้านค้า
@app.route('/insert_shop', methods=['POST'])
def insert_shop():
    shop_name = request.form['shop_name']
    cur = mysql.connection.cursor()
    cur.execute("INSERT INTO shops (name) VALUES (%s)", (shop_name,))
    mysql.connection.commit()
    cur.close()
    return redirect(url_for('add_page'))

# Logic: เพิ่มสินค้า
@app.route('/insert_product', methods=['POST'])
def insert_product():
    name = request.form['name']
    price = request.form['price']
    shop_id = request.form['shop_id']
    cur = mysql.connection.cursor()
    cur.execute("INSERT INTO products (name, price, shop_id) VALUES (%s, %s, %s)", (name, price, shop_id))
    mysql.connection.commit()
    cur.close()
    return redirect(url_for('index'))

# Logic: ลบสินค้า
@app.route('/delete/<int:id>')
def delete_product(id):
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM products WHERE id = %s", (id,))
    mysql.connection.commit()
    cur.close()
    return redirect(url_for('manage_page'))

if __name__ == '__main__':
    app.run(debug=True)