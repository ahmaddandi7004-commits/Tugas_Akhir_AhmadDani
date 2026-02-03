from flask import Flask, render_template
import mysql.connector

app = Flask(__name__)

# Konfigurasi koneksi database (ganti dengan kredensial Anda)
db_config = {
    'host': 'localhost',
    'user': 'root',  # Ganti dengan username MySQL Anda
    'password': '',  # Ganti dengan password MySQL Anda
    'database': 'db_ahmad_jadwal'
}

def get_db_connection():
    return mysql.connector.connect(**db_config)

@app.route('/')
def index():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    # Query untuk menampilkan jadwal dengan join ke guru dan mapel
    query = """
    SELECT j.id_jadwal, j.hari, j.jam_awal, j.jam_akhir, j.kelas, 
           g.nama AS nama_guru, m.nama_mapel
    FROM dani_jadwal j
    JOIN dani_guru g ON j.id_guru = g.id_guru
    JOIN dani_mapel m ON j.id_mapel = m.id_mapel
    ORDER BY j.hari, j.jam_awal
    """
    cursor.execute(query)
    jadwal = cursor.fetchall()
    
    cursor.close()
    conn.close()
    
    return render_template('index.html', jadwal=jadwal)

if __name__ == '__main__':
    app.run(debug=True)