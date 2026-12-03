import { GoogleGenAI } from "@google/genai";

const DEFAULT_MODEL = process.env.GEMINI_MODEL || "gemini-3.8-flash";

function getClient(): GoogleGenAI {
    const apiKey = process.env.GEMINI_API_KEY || process.env.GOOGLE_GENAI_API_KEY;
    if (apiKey) return new GoogleGenAI({ apiKey });
    // Optional: Vertex AI with your gcloud credentials (Application Default Credentials)
    if (process.env.GOOGLE_GENAI_USE_VERTEXAI === "true") {
        return new GoogleGenAI({
            vertexai: true,
            project: process.env.GOOGLE_CLOUD_PROJECT,
            location: process.env.GOOGLE_CLOUD_LOCATION || "global",
        });
    }
    console.error("Gemini Service: Missing GEMINI_API_KEY (or GOOGLE_GENAI_API_KEY)");
    throw new Error("Missing Google API Key");
}

export interface TravelPlan {
    intro: string;
    days: {
        day: number;
        title: string;
        activities: string[];
    }[];
    hiddenGem: {
        title: string;
        description: string;
    };
    localFood: {
        dish: string;
        description: string;
    };
}

export const GeminiService = {
    generateTravelPlan: async (destinationName: string, context?: string): Promise<TravelPlan | null> => {
        try {
            const ai = getClient();

            const prompt = `
        Act as an expert travel guide. Create a 3-day itinerary for ${destinationName} ${context ? `(${context})` : ''}.
        
        Requirements:
        - Tone: Enthusiastic, immersive, and practical.
        - Language: Spanish (Español).
        - Output Format: JSON ONLY. Do not use Markdown code blocks.
        
        JSON Schema:
        {
          "intro": "1 sentence hook",
          "days": [
            { "day": 1, "title": "Theme of the day (e.g. Historic Center)", "activities": ["Activity 1", "Activity 2", "Activity 3"] }
          ],
          "hiddenGem": { "title": "Name", "description": "Why it is special" },
          "localFood": { "dish": "Name", "description": "What is it" }
        }
      `;

            const response = await ai.models.generateContent({
                model: DEFAULT_MODEL,
                contents: prompt,
                config: {
                    responseMimeType: "application/json",
                },
            });

            const text = response.text;
            if (!text) {
                throw new Error("Empty response from Gemini");
            }

            return JSON.parse(text) as TravelPlan;

        } catch (error) {
            console.error("Gemini AI Error:", error);
            return null;
        }
    }
};
