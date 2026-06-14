from flask import Flask, render_template

app = Flask(__name__)

# 1. Halaman Home
@app.route('/')
def home():
    return render_template('index.html')

# 2. Halaman Profil Program Studi
@app.route('/profil')
def profil():
    return render_template('profil.html')

# 3. Halaman Daftar Dosen
@app.route('/dosen')
def dosen():
    data_dosen = [
        {'nama': 'Dr. jack sparo, M.Kom.', 'bidang': 'Kecerdasan Buatan'},
        {'nama': 'jonh wick, S.T., M.T.', 'bidang': 'Algoritma dan Pemrograman'},
        {'nama': 'M Nazar, Ph.D.', 'bidang': 'Arsitektur Sistem'}
    ]
    return render_template('dosen.html', dosen=data_dosen)

# 4. Halaman Daftar Mahasiswa
@app.route('/mahasiswa')
def mahasiswa():
    data_mahasiswa = [
        {'nim': '24210001', 'nama': 'Budi Santoso', 'status': 'Aktif'},
        {'nim': '24210002', 'nama': 'Siti minah', 'status': 'Aktif'},
        {'nim': '24210003', 'nama': 'Joko Widodo', 'status': 'Cuti'},
        {'nim': '24210004', 'nama': 'Rina Permata', 'status': 'Lulus'},
        {'nim': '24210005', 'nama': 'Tono Supriyanto', 'status': 'Aktif'},
        {'nim': '24210006', 'nama': 'Ayu Lestari', 'status': 'Cuti'},
        {'nim': '24210007', 'nama': 'Deni Setiawan', 'status': 'Aktif'},
        {'nim': '24210008', 'nama': 'Eka Saputra', 'status': 'Drop Out'},
        {'nim': '24210009', 'nama': 'Fajar Siddiq', 'status': 'Aktif'},
        {'nim': '24210010', 'nama': 'Gita Gutawa', 'status': 'Aktif'},
    ]
    return render_template('mahasiswa.html', mahasiswa=data_mahasiswa)

if __name__ == '__main__':
    app.run(debug=True)