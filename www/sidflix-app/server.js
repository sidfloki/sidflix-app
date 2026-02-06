const express = require("express");
const fetch = require("node-fetch");
const app = express();
const PORT = 3000;

// السماح بالوصول من أي جهاز
const cors = require("cors");
app.use(cors());

// الصفحة الرئيسية
app.get("/", (req, res) => {
    res.send("<h1>SidFlix API Proxy</h1><p>افتح /movies لعرض الأفلام</p>");
});

// جلب بيانات الأفلام مع اللوجو
app.get("/movies", async (req, res) => {
    try {
        const response = await fetch("https://sidflix-api.onrender.com/api");
        const data = await response.json();

        // استخراج الاسم + الرابط + اللوجو لكل عنصر
        const movies = data.map(item => ({
            name: item.name || item.title || "No name",
            url: item.url || item.stream || "#",
            logo: item.logo || item.poster || ""
        }));

        res.json(movies);
    } catch (err) {
        res.status(500).json({ error: err.toString() });
    }
});

// تشغيل السيرفر
app.listen(PORT, () => console.log(`Server running on port ${PORT}`));
