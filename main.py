import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from flask import Flask, render_template, request, jsonify
import os

app = Flask(__name__)

# Load và xử lý dữ liệu
def load_data():
    data_path = os.path.join(os.path.dirname(__file__), 'movie_film', 'movie_data', 'movies.csv')
    # Đọc file CSV với index_col=0 để bỏ qua cột index đầu tiên
    data = pd.read_csv(data_path, encoding="latin-1", sep="\t", index_col=0)
    data["genres"] = data["genres"].apply(lambda x: x.replace("|", " ").replace("-", ""))
    return data

# Khởi tạo dữ liệu toàn cục
print("Đang tải dữ liệu...")
data = load_data()
print(f"Đã tải {len(data)} phim")

# Tạo TF-IDF Matrix
print("Đang tạo TF-IDF Matrix...")
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(data["genres"])
print(f"TF-IDF Matrix shape: {tfidf_matrix.shape}")

# Tính Cosine Similarity
print("Đang tính Cosine Similarity...")
cosine_sim = cosine_similarity(tfidf_matrix)
print(f"Cosine Similarity Matrix shape: {cosine_sim.shape}")

# Tạo danh sách phim
movies_list = data["title"].tolist()
genres_list = data["genres"].tolist()

print("✅ Hoàn tất khởi tạo!")


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/movies', methods=['GET'])
def get_movies():
    """API lấy danh sách tất cả phim"""
    return jsonify({
        'movies': [{'title': row['title'], 'genres': row['genres']} 
                   for _, row in data.iterrows()],
        'total': len(data)
    })


@app.route('/api/movies-data', methods=['GET'])
def get_movies_data():
    """API lấy dữ liệu phim cho frontend"""
    movies = []
    for _, row in data.iterrows():
        movies.append({
            'title': row['title'],
            'genres': row['genres'],
            'genreList': row['genres'].split()
        })
    return jsonify({'movies': movies})


@app.route('/api/recommend', methods=['POST'])
def recommend():
    """API gợi ý phim"""
    data_request = request.json
    movie_title = data_request.get('movie', '')
    top_k = data_request.get('top_k', 10)

    # Tìm index của phim
    movie_index = None
    
    # Tìm chính xác trước
    exact_match = data[data['title'] == movie_title]
    if not exact_match.empty:
        movie_index = exact_match.index[0]
    else:
        # Tìm gần khớp (case-insensitive)
        similar_movies = data[data['title'].str.lower().str.contains(movie_title.lower(), na=False)]
        if not similar_movies.empty:
            movie_index = similar_movies.index[0]
            movie_title = similar_movies.iloc[0]['title']
        else:
            # Tìm với từ khóa đơn giản hơn
            keywords = movie_title.lower().replace('(', '').replace(')', '').split()
            for keyword in keywords:
                if len(keyword) > 3:  # Chỉ tìm với từ có độ dài > 3
                    partial_match = data[data['title'].str.lower().str.contains(keyword, na=False)]
                    if not partial_match.empty:
                        movie_index = partial_match.index[0]
                        movie_title = partial_match.iloc[0]['title']
                        break
    
    if movie_index is None:
        # Không tìm thấy, trả về danh sách gợi ý
        all_titles = data['title'].tolist()
        suggestions = [m for m in all_titles if movie_title.lower() in m.lower()][:5]
        return jsonify({
            'error': f'Không tìm thấy phim "{movie_title}"',
            'suggestions': suggestions
        }), 404
    
    # Lấy điểm similarity
    # Chuyển index của DataFrame về số thứ tự để dùng với cosine_sim
    movie_loc = data.index.get_loc(movie_index)
    sim_scores = list(enumerate(cosine_sim[movie_loc]))

    # Sắp xếp và lấy top K (loại bỏ phim đã chọn)
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    sim_scores = [(i, score) for i, score in sim_scores if i != movie_loc]
    sim_scores = sim_scores[:top_k]

    # Lấy thông tin phim gợi ý
    recommendations = []
    for idx, score in sim_scores:
        recommendations.append({
            'title': data.iloc[idx]['title'],
            'genres': data.iloc[idx]['genres'],
            'score': round(score, 4)
        })

    # Thông tin phim đã chọn
    selected_movie = {
        'title': movie_title,
        'genres': data.loc[movie_index]['genres']
    }
    
    return jsonify({
        'selected_movie': selected_movie,
        'recommendations': recommendations,
        'stats': {
            'total_movies': len(movies_list),
            'avg_score': round(sum(s[1] for s in sim_scores) / len(sim_scores), 4) if sim_scores else 0,
            'max_score': round(sim_scores[0][1], 4) if sim_scores else 0,
            'min_score': round(sim_scores[-1][1], 4) if sim_scores else 0
        }
    })


@app.route('/api/search', methods=['GET'])
def search():
    """API tìm kiếm phim"""
    query = request.args.get('q', '').lower()
    if not query:
        return jsonify({'results': []})
    
    results = [m for m in movies_list if query in m.lower()]
    return jsonify({'results': results[:20]})


if __name__ == '__main__':
    # Tạo thư mục templates nếu chưa có
    templates_dir = os.path.join(os.path.dirname(__file__), 'templates')
    if not os.path.exists(templates_dir):
        os.makedirs(templates_dir)
    
    # Copy file HTML vào thư mục templates
    import shutil
    html_source = os.path.join(os.path.dirname(__file__), 'index.html')
    html_dest = os.path.join(templates_dir, 'index.html')
    
    if os.path.exists(html_source):
        shutil.copy(html_source, html_dest)
        print(f"✅ Đã copy index.html vào thư mục templates")
    
    print("\n" + "="*50)
    print(" HỆ THỐNG GỢI Ý PHIM ĐÃ SẴN SÀNG!")
    print("="*50)
    print(" Mở trình duyệt và truy cập: http://localhost:5000")
    print(" Số lượng phim:", len(movies_list))
    print("Số lượng genres:", len(vectorizer.get_feature_names_out()))
    print("="*50 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
