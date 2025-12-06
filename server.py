from flask import Flask, render_template
from post import Post

app = Flask(__name__)

@app.route('/')
def home():
    post_data = Post()
    all_posts = post_data.get_all_posts()
    return render_template('index.html', posts=all_posts)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/post/<int:post_id>')
def post(post_id):
    post_data = Post()
    post = post_data.get_post(post_id-1)
    return render_template('post.html', post=post)


if __name__ == '__main__':
    app.run(debug=True)