from flask import request, flash, redirect, url_for
from flask_appbuilder import BaseView, expose
from app.extensions import db
from app.models.receta import Receta
from app.models.ingrediente import Ingrediente
from app.models.receta_ingrediente import RecetaIngrediente


class RecetaIngredienteMultiView(BaseView):

    route_base = "/receta-ingredientes-multi"

    @expose("/<int:receta_id>", methods=["GET", "POST"])
    def agregar(self, receta_id):
        receta = db.session.get(Receta, receta_id)
        if not receta:
            flash("Receta no encontrada", "danger")
            return redirect(url_for("RecetaModelView.list"))

        ingredientes = db.session.query(Ingrediente).order_by(Ingrediente.nombre).all()

        if request.method == "POST":
            ingrediente_ids = request.form.getlist("ingrediente_id[]")
            cantidades = request.form.getlist("cantidad[]")

            guardados = 0
            for ing_id, cant in zip(ingrediente_ids, cantidades):
                if not ing_id or not cant:
                    continue
                ya_existe = (
                    db.session.query(RecetaIngrediente)
                    .filter_by(receta_id=receta.id, ingrediente_id=int(ing_id))
                    .first()
                )
                if ya_existe:
                    continue
                nuevo = RecetaIngrediente(
                    receta_id=receta.id,
                    ingrediente_id=int(ing_id),
                    cantidad=float(cant),
                )
                db.session.add(nuevo)
                guardados += 1

            if guardados:
                db.session.commit()
                flash(f"Se agregaron {guardados} ingrediente(s) a la receta.", "success")
            else:
                flash("No se agregó ningún ingrediente nuevo (revisa filas vacías o duplicadas).", "warning")

            return redirect(url_for("RecetaModelView.show", pk=receta.id))

        return self.render_template(
            "receta_ingredientes_multi.html",
            receta=receta,
            ingredientes=ingredientes,
        )