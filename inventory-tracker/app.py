from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    Response
)

from io import StringIO
import csv

from models import db, Asset


app = Flask(__name__)

app.config["SECRET_KEY"] = "change-this-key"

app.config["SQLALCHEMY_DATABASE_URI"] = (
    "sqlite:///inventory.db"
)

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False


db.init_app(app)


with app.app_context():
    db.create_all()


# ---------------------------------
# Dashboard
# ---------------------------------

@app.route("/")
def dashboard():

    search = request.args.get("search", "")

    if search:
        assets = Asset.query.filter(
            Asset.asset_name.contains(search)
        ).all()
    else:
        assets = Asset.query.order_by(
            Asset.asset_id.desc()
        ).all()

    total_assets = Asset.query.count()

    available_count = Asset.query.filter_by(
        status="Available"
    ).count()

    assigned_count = Asset.query.filter_by(
        status="Assigned"
    ).count()

    retired_count = Asset.query.filter_by(
        status="Retired"
    ).count()

    return render_template(
        "dashboard.html",
        assets=assets,
        total_assets=total_assets,
        available_count=available_count,
        assigned_count=assigned_count,
        retired_count=retired_count,
        search=search
    )


# ---------------------------------
# Add Asset
# ---------------------------------

@app.route("/add", methods=["GET", "POST"])
def add_asset():

    if request.method == "POST":

        asset = Asset(
            asset_name=request.form["asset_name"],
            category=request.form["category"],
            serial_number=request.form["serial_number"],
            assigned_user=request.form["assigned_user"],
            location=request.form["location"],
            status=request.form["status"]
        )

        db.session.add(asset)
        db.session.commit()

        flash(
            "Asset added successfully.",
            "success"
        )

        return redirect(url_for("dashboard"))

    return render_template("add_asset.html")


# ---------------------------------
# Edit Asset
# ---------------------------------

@app.route("/edit/<int:asset_id>",
           methods=["GET", "POST"])
def edit_asset(asset_id):

    asset = Asset.query.get_or_404(asset_id)

    if request.method == "POST":

        asset.asset_name = request.form[
            "asset_name"
        ]

        asset.category = request.form[
            "category"
        ]

        asset.serial_number = request.form[
            "serial_number"
        ]

        asset.assigned_user = request.form[
            "assigned_user"
        ]

        asset.location = request.form[
            "location"
        ]

        asset.status = request.form[
            "status"
        ]

        db.session.commit()

        flash(
            "Asset updated successfully.",
            "success"
        )

        return redirect(
            url_for("dashboard")
        )

    return render_template(
        "edit_asset.html",
        asset=asset
    )


# ---------------------------------
# Delete Asset
# ---------------------------------

@app.route("/delete/<int:asset_id>")
def delete_asset(asset_id):

    asset = Asset.query.get_or_404(asset_id)

    db.session.delete(asset)
    db.session.commit()

    flash(
        "Asset deleted successfully.",
        "danger"
    )

    return redirect(
        url_for("dashboard")
    )


# ---------------------------------
# CSV Export
# ---------------------------------

@app.route("/export")
def export_csv():

    output = StringIO()

    writer = csv.writer(output)

    writer.writerow(
        [
            "Asset ID",
            "Asset Name",
            "Category",
            "Serial Number",
            "Assigned User",
            "Location",
            "Status"
        ]
    )

    assets = Asset.query.all()

    for asset in assets:
        writer.writerow([
            asset.asset_id,
            asset.asset_name,
            asset.category,
            asset.serial_number,
            asset.assigned_user,
            asset.location,
            asset.status
        ])

    csv_data = output.getvalue()

    return Response(
        csv_data,
        mimetype="text/csv",
        headers={
            "Content-Disposition":
            "attachment; filename=assets.csv"
        }
    )


# ---------------------------------
# Run Application
# ---------------------------------

if __name__ == "__main__":
    app.run(
        debug=True
    )