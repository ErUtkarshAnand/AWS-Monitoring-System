from flask import *

from monitor import *
from alerts import *
from autoscale import *
from database import *

app = Flask(__name__)

@app.route('/')

def dashboard():

    metrics = get_all_metrics()

    cpu = metrics['cpu']
    network_in = metrics['networkin']
    network_out = metrics['networkout']

    instance_status = "Running"

    scaling_status = "Normal"

    # Save CPU logs

    save_log(cpu)

    # Alert + autoscaling logic

    if cpu > 70:

        send_alert(cpu)

        scale(cpu)

        scaling_status = "Scaling Triggered"

    return render_template(

        'dashboard.html',

        cpu=cpu,

        network_in=network_in,

        network_out=network_out,

        instance_status=instance_status,

        scaling_status=scaling_status

    )


if __name__=="__main__":

    app.run(debug=True)