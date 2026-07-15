from flask import Flask, jsonify, request

from app import storage


def create_app():
    app = Flask(__name__)
    storage.ensure_table_and_bucket()

    @app.get("/health")
    def health():
        return jsonify({"status": "ok"}), 200

    @app.get("/api/items")
    def list_or_get_items():
        args = request.args
        if not args:
            return jsonify({"items": storage.list_items()}), 200
        if set(args) != {"id"}:
            return jsonify({"error": "only the 'id' parameter is supported"}), 400

        item = storage.get_item(args["id"])
        if item is None:
            return jsonify({"error": "item not found"}), 404
        return jsonify(item), 200

    @app.post("/api/items")
    def create_item():
        data = request.get_json(silent=True) or {}
        item_id = data.get("id")
        name = data.get("name")
        if not item_id or not name:
            return jsonify({"error": "id and name are required"}), 400

        item = {"id": item_id, "name": name}
        if not storage.save_item(item):
            return jsonify({"error": "item already exists"}), 409
        return jsonify(item), 201

    @app.put("/api/items/<item_id>")
    def update_item(item_id):
        data = request.get_json(silent=True) or {}
        name = data.get("name")
        if not name:
            return jsonify({"error": "name is required"}), 400

        item = {"id": item_id, "name": name}
        if not storage.update_item(item):
            return jsonify({"error": "item not found"}), 404
        return jsonify(item), 200

    @app.delete("/api/items/<item_id>")
    def delete_item(item_id):
        if not storage.delete_item(item_id):
            return jsonify({"error": "item not found"}), 404
        return "", 204

    return app
