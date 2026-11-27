from flask import Flask, render_template_string, request

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Auto Video Studio</title>
    <style>
        body {
            margin: 0;
            font-family: Arial, sans-serif;
            background: #0b0f14;
            color: white;
        }

        .container {
            max-width: 700px;
            margin: auto;
            padding: 24px;
        }

        h1 {
            font-size: 30px;
            margin-bottom: 5px;
        }

        .subtitle {
            color: #9ca3af;
            margin-bottom: 25px;
        }

        .card {
            background: #151b23;
            border: 1px solid #293241;
            border-radius: 18px;
            padding: 20px;
            margin-bottom: 16px;
        }

        label {
            display: block;
            color: #cbd5e1;
            margin-bottom: 8px;
        }

        select, input {
            width: 100%;
            box-sizing: border-box;
            padding: 14px;
            border-radius: 12px;
            border: 1px solid #374151;
            background: #0f141b;
            color: white;
            font-size: 16px;
        }

        button {
            width: 100%;
            padding: 16px;
            border: 0;
            border-radius: 14px;
            background: #2563eb;
            color: white;
            font-size: 17px;
            font-weight: bold;
            margin-top: 15px;
        }

        .status {
            margin-top: 20px;
            padding: 15px;
            background: #111827;
            border-radius: 12px;
            color: #93c5fd;
        }

        .category {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 10px;
            margin-top: 15px;
        }

        .category div {
            background: #1d2633;
            padding: 15px;
            border-radius: 12px;
            text-align: center;
        }
    </style>
</head>

<body>
<div class="container">

    <h1>🎬 Auto Video Studio</h1>

    <div class="subtitle">
        AI Content Creation Dashboard
    </div>

    <div class="card">

        <label>Content Type</label>

        <select id="type">
            <option>🤖 AI Story</option>
            <option>🎬 Movie Recap</option>
            <option>⚽ Football Recap</option>
            <option>🥊 Boxing Recap</option>
            <option>😂 Funny Short</option>
            <option>📰 Current News</option>
            <option>🎵 Kids Story & Song</option>
        </select>

        <br><br>

        <label>Topic</label>

        <input
            id="topic"
            placeholder="ဥပမာ - Today's football news"
        >

        <label style="margin-top:15px;">
            Video Length
        </label>

        <select id="length">
            <option>30 seconds</option>
            <option selected>60 seconds</option>
            <option>3 minutes</option>
            <option>5 minutes</option>
        </select>

        <button onclick="generateVideo()">
            🚀 Generate Video
        </button>

        <div id="status"></div>

    </div>

    <div class="card">

        <h2>📚 Content Categories</h2>

        <div class="category">
            <div>🤖 AI Story</div>
            <div>🎬 Movie</div>
            <div>⚽ Football</div>
            <div>🥊 Boxing</div>
            <div>😂 Funny</div>
            <div>📰 News</div>
            <div>🎵 Kids</div>
            <div>🔥 Trending</div>
        </div>

    </div>

</div>

<script>

function generateVideo() {

    const type =
        document.getElementById("type").value;

    const topic =
        document.getElementById("topic").value;

    const length =
        document.getElementById("length").value;

    document.getElementById("status").innerHTML =
        "<div class='status'>" +
        "⏳ Creating video...<br><br>" +
        "Category: " + type + "<br>" +
        "Topic: " + (topic || "Auto topic") + "<br>" +
        "Length: " + length +
        "</div>";

}

</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/generate", methods=["POST"])
def generate():
    return {
        "status": "queued",
        "message": "Video generation started"
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
