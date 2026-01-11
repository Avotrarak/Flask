from flask import Flask, render_template,url_for, request
app = Flask(__name__)
app.app_context().push()
app.config.from_object('config')

from .utils import find_content, OpenGraphImage
@app.route('/')
def index():
	if 'img' in request.args:
		img = request.args['img']
		og_image = url_for('static', filename=img, _external=True)
		og_url = url_for('index', _external=True)
		
	else:
		description = """Toi, tu sais comment utiliser la console ! Jamais à court d'idées pour réaliser ton objectif, tu es déterminé-e et persévérant-e.
	  	Tes amis disent d'ailleurs volontiers que tu as du caractère et que tu ne te laisses pas marcher sur les pieds. 
	  	Un peu hacker sur les bords, tu aimes trouver des solutions à tout problème. 
		N'aurais-tu pas un petit problème d'autorité ? ;-)"""

		og_image = url_for('static', filename='tmp/sample.jpg', _external=True)
		og_url = url_for('index', _external=True)
	return render_template('index.html',
						user_name ="Julio",
						user_image=url_for('static',
						 filename='img/profile.png'),
						 description=description, blur=True,
						 og_url = og_url,
						 og_image=og_image)

@app.route('/result/')
def result():
	gender = request.args.get('gender')
	description = find_content(gender).description
	user_name = request.args.get('first_name')
	uid = request.args.get('id')
	profile_pic = 'htpp://graph.facebook.com/' + uid + '/picture?type=large'
	img = OpenGraphImage(uid, user_name, description).location
	og_url = url_for('result', _external=True, img=img)
	return render_template('result.html',
						user_name=user_name,
						user_image=profile_pic,
						description=description,
						og_url=og_url)
if __name__ == "__main__":
	app.run()
