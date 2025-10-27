# Used PC Builder - Assignment Grading

## Overall Grade: 78/100

---

## Breakdown by Criteria

### 1. Completeness of API Endpoint Definitions (30 points)
**Score: 22/30**

**Strengths:**
- Core functionality covered with auth, parts browsing/filtering, and build creation endpoints
- Good use of query parameters for filtering parts (category, brand, condition, search)
- Pagination implemented with page/pageSize parameters

**Areas for Improvement:**
- Very limited endpoint coverage - missing many CRUD operations (no GET/PATCH for builds, no user profile management)
- No endpoints for viewing other users' public builds or browsing community builds
- Missing compatibility checking endpoints despite mentioning it as a core feature in description
- No price comparison or tracking endpoints even though PriceOfPart table exists in data model
- GET /api/users/{id} endpoint doesn't match REST conventions and unclear why it requires auth
- BuildInput schema stores parts as strings instead of referencing Part IDs, making it disconnected from the Parts system

---

### 2. Clarity and Accuracy of Data Models (25 points)
**Score: 18/25**

**Strengths:**
- Basic entities defined (User, Parts, Builds, BuildList, PriceOfPart)
- Required fields and data types specified
- Good addition of PriceOfPart for tracking prices across websites

**Areas for Improvement:**
- Significant mismatch between data models in PDF and OpenAPI schema - BuildInput uses strings for parts instead of IDs
- Parts model has "If_custom" field in PDF but handled differently in API (separate /custom endpoint)
- Missing key fields in OpenAPI schemas (e.g., Part missing manufacturer field that's in PDF)
- BuildList join table not represented in OpenAPI at all - builds store parts as strings, not IDs
- Condition enum inconsistent between Part and PartCustomInput ("used" only in PartCustomInput)
- No specification of field lengths or additional constraints (e.g., price must be positive)
- Data model mentions "forum posts" relationship but no forum functionality in API

---

### 3. Logical Structure of Database Schema (20 points)
**Score: 14/20**

**Strengths:**
- Basic table structure with primary and foreign keys identified
- BuildList join table properly designed for many-to-many relationship
- PriceOfPart table shows good thinking about tracking price history

**Areas for Improvement:**
- Major disconnect between database schema and API implementation - BuildInput doesn't use Part IDs
- BuildList table defined in schema but not utilized in API design at all
- Missing indexes for frequently queried fields (category, brand, condition for Parts)
- No constraints specified (unique, check, not null beyond "required")
- Sample data in tables doesn't align well (Parts table only shows 1 row, BuildList shows UserID field not in schema definition)
- No consideration of cascading deletes or referential integrity
- PriceOfPart table defined but no API endpoints to use it

---

### 4. Authentication, Middleware, and Error Handling (15 points)
**Score: 13/15**

**Strengths:**
- JWT authentication clearly specified with Bcrypt for password hashing
- CORS and logging middleware mentioned appropriately
- FastAPI's built-in exception system for error handling is reasonable
- Testing strategy includes Postman and automation

**Areas for Improvement:**
- No discussion of token expiration or refresh token mechanism
- Authorization not addressed - how to prevent users from deleting others' parts?
- Error response structure in OpenAPI is minimal (just "detail" field)

---

### 5. Overall Organization and Presentation (10 points)
**Score: 10/10**

**Strengths:**
- Clean, well-structured document with all required sections
- Clear tables for endpoints with detailed request/response examples
- Sample database tables with realistic data
- Good project description explaining the value proposition

**Bonus Points:**
- Excellent attention to detail in endpoint tables with JSON examples
- Professional formatting throughout

---

## Summary Comments


**Critical Issues:**
1. **Major architectural problem**: BuildInput stores parts as strings rather than referencing Part IDs, completely bypassing the Parts system
2. **Missing functionality**: No compatibility checking despite being a core feature mentioned in description
3. **Incomplete API**: Missing many standard operations (view builds, update builds, price tracking, user profiles)
4. **Schema-API mismatch**: BuildList join table and PriceOfPart not integrated into API design

**Main Recommendations for Improvement:**
1. **Fix the builds system**: BuildInput should reference Part IDs, not store strings - use the BuildList join table properly
2. Add compatibility checking endpoints using socket_type and other part attributes
3. Expand API to include viewing/searching builds, price history, and user profile management
4. Reconcile differences between PDF data models and OpenAPI schemas
5. Add endpoints to utilize the PriceOfPart table for price tracking feature

---

**Grade Distribution:**
- API Endpoints: 22/30
- Data Models: 18/25
- Database Schema: 14/20
- Auth/Middleware/Error Handling: 13/15
- Organization/Presentation: 10/10 

**Total: 78/100**

---

## Additional Notes

**Design Red Flags:**
- The BuildInput accepting raw strings for parts defeats the purpose of having a Parts database
- No way to ensure build compatibility since parts aren't actually linked to the Parts table
- Cannot calculate actual build cost since strings don't reference real part prices
