from flask import Flask, jsonify, request


def create_app():
    app = Flask(__name__)
    items = {}
    next_id = 1

    @app.get("/health")
    def health():
        return jsonify({"status": "ok"}), 200

    @app.get("/api/items")
    def list_items():
        return jsonify({"items": list(items.values())}), 200

    @app.post("/api/items")
    def create_item():
        nonlocal next_id

        data = request.get_json(silent=True) or {}
        name = data.get("name")
        if not name:
            return jsonify({"error": "name is required"}), 400

        item = {"id": next_id, "name": name}
        items[next_id] = item
        next_id += 1

        return jsonify(item), 201

    @app.get("/api/items/<int:item_id>")
    def get_item(item_id):
        item = items.get(item_id)
        if item is None:
            return jsonify({"error": "item not found"}), 404

        return jsonify(item), 200

    @app.put("/api/items/<int:item_id>")
    def update_item(item_id):
        if item_id not in items:
            return jsonify({"error": "item not found"}), 404

        data = request.get_json(silent=True) or {}
        name = data.get("name")
        if not name:
            return jsonify({"error": "name is required"}), 400

        items[item_id] = {"id": item_id, "name": name}
        return jsonify(items[item_id]), 200

    @app.delete("/api/items/<int:item_id>")
    def delete_item(item_id):
        if item_id not in items:
            return jsonify({"error": "item not found"}), 404

        del items[item_id]
        return "", 204

    return app
