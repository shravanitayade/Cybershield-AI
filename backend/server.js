const express = require("express");
const cors = require("cors");

const app = express();
app.use(cors({
    origin: [
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ]
}));

const PORT = 5000;

// Our local Python ML service address.
const ML_SERVICE_URL = "http://127.0.0.1:8000";

// Convert incoming JSON requests into JavaScript objects.
app.use(express.json({ limit: "16kb" }));


// Home endpoint.
app.get("/", (req, res) => {
    res.json({
        message: "Welcome to CyberShield AI Backend"
    });
});


// Backend health endpoint.
app.get("/health", (req, res) => {
    res.json({
        status: "ok",
        service: "express-backend"
    });
});


// Message analysis endpoint.
app.post("/api/analyze/message", async (req, res) => {

    // Read the user's message from the JSON body.
    const message = req.body?.message;

    // Check that the input is a string.
    if (typeof message !== "string") {
        return res.status(400).json({
            error: "Message must be a string."
        });
    }

    // Remove unnecessary spaces.
    const cleanedMessage = message.trim();

    // Reject empty or excessively long messages.
    if (
        cleanedMessage.length === 0 ||
        cleanedMessage.length > 5000
    ) {
        return res.status(400).json({
            error: "Message must contain 1 to 5000 characters."
        });
    }

    try {
        // Send the message to our Python FastAPI service.
        const mlResponse = await fetch(
            `${ML_SERVICE_URL}/predict/sms`,
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    message: cleanedMessage
                }),
                signal: AbortSignal.timeout(5000)
            }
        );

        // Check whether FastAPI returned a successful response.
        if (!mlResponse.ok) {
            return res.status(502).json({
                error: "ML service returned an error."
            });
        }

        // Convert the response JSON into a JavaScript object.
        const prediction = await mlResponse.json();

        // Return the prediction to our caller.
        return res.status(200).json({
            success: true,
            analysis_type: "sms_spam",
            result: prediction
        });

    } catch (error) {
        // Handle a timeout or unavailable ML service.
        if (
            error.name === "TimeoutError" ||
            error.name === "AbortError"
        ) {
            return res.status(504).json({
                error: "ML service request timed out."
            });
        }

        return res.status(503).json({
            error: "ML service is unavailable."
        });
    }
});


// Handle malformed JSON requests.
app.use((error, req, res, next) => {
    if (error instanceof SyntaxError && error.status === 400) {
        return res.status(400).json({
            error: "Invalid JSON request body."
        });
    }

    if (error.status === 413) {
        return res.status(413).json({
            error: "Request body is too large."
        });
    }

    return res.status(500).json({
        error: "Internal server error."
    });
});


// Start the backend server.
app.listen(PORT, "127.0.0.1", () => {
    console.log(
        `CyberShield AI backend running at http://127.0.0.1:${PORT}`
    );
});