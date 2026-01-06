 else:
        tasks = MyTask.query.order_by(MyTask.created).all()
        return render_template('index.html',tasks = tasks)