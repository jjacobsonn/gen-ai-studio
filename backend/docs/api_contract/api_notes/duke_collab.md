# API Contract Collaboration with Duke - (Frontend-Backend Integration)

## Summary of Conversation - (January 20, 2025)

**Key Discussion Points:**
1. **Gallery Design**:
- The gallery could display AI-generated paintings with metadata (e.g., original prompt, artist inspiration, generation settings).
- Metadata will allow users to replicate or tweak past generations and serve as historical records for the gallery.
- **Design Suggestion**: Dropdowns and a MadLib-style input structure Duke suggested for user prompts.

2. **MVP Priorities**:
- Focus on the "Generating Painting" endpoint first.
- Metadata (style, artist, prompt, etc.) would be critical for the gallery and generation responses.

3. **User Input Structure**:
- Duke suggested combining dropdown menus with a MadLib-style structure to simplify user inputs:
    - Dropdowns for art styles, artists, and events.
    - Optional free-text fields for added customization.
- Optional: Keywords or free-text fields for additional customization.
- Agreement that dropdown options might require a database or structured file to store and retrieve pre-defined options dynamically.

4. **Error Handling**:
 - Need to clarify how the frontend will handle backend errors, like a 500 response.

5. **Questions Raised**:
- Should the backend send status updates (e.g., "Generating...") for async progress bars?
- What specific data formats does the frontend require?

## Follow-Up Questions for Duke
1. What is the minimum viable set of features to deliver by February?
    - Example: Image generation, metadata storage, basic gallery functionality.
2.  Should the backend provide dynamic dropdown data, or will the frontend handle it statically?
3. Are there specific fallback mechanisms you envision for error handling?
4. Will the frontend handle client-side validation, or should the backend account for missing/invalid fields?
5. What features or endpoints should we prioritize for the MVP?
    - Example: Should we focus on generating images first or developing the gallery?
6. What data formats do you plan to send for each request?
    - Example: JSON with fields for prompt, style, and options.
7. How will the frontend handle errors?
    - Example: Should we include error codes and retry options?
8. Do you need specific metadata for UI elements like progress bars?

# Questions Backend + Frontend API Contract
1. Should the backend cache generated images for faster gallery loading?
2. What database solution is ideal for storing prompts, metadata, and user-generated content (PostgreSQL, SQLite, or a NoSQL option like MongoDB)?
3. Do we need to design the database to support search/filter functionality for the gallery (e.g., by style, artist, or prompt)?
4. Should the database track user interactions (e.g., favorited images or download counts) for analytics or personalized features?
5. Should we prioritize WebSocket support for real-time updates?
6. Should the backend cache generated images for faster gallery loading or rely solely on a database for retrieval?
7. Should metadata (e.g., prompts, settings) and generated images be stored together, or should metadata and images be decoupled for flexibility?
8. How long should cached or stored images remain accessible to users (e.g., expiration policies)?
9. Should we prioritize WebSocket support for real-time progress updates, or would periodic polling suffice for the MVP?
10. What level of detail should the metadata include in the response (e.g., prompt, style, solver, model version, timestamp)?
11. Should the backend dynamically serve dropdown options (e.g., styles, artists) to the frontend, or should they be static and managed client-side?
12. How should the backend handle invalid or incomplete input from the frontend? For example:
    - Reject the request with an error response.
    - Attempt to fill missing fields with defaults.
13. How should the backend communicate errors to the frontend (e.g., HTTP status codes with detailed error messages)?


