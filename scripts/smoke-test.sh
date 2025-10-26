#!/bin/bash
set -e

echo "🔥 Running Smoke Tests for Northwind API..."
echo

API_URL="${API_URL:-http://localhost:5000}"
ADMIN_EMAIL="${ADMIN_EMAIL:-admin@northwind.com}"
ADMIN_PASSWORD="${ADMIN_PASSWORD:-Admin123!}"

echo "API URL: $API_URL"
echo

# Colors
GREEN='\033[0;32m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Test counter
TESTS_PASSED=0
TESTS_FAILED=0

test_endpoint() {
    local name="$1"
    local method="$2"
    local endpoint="$3"
    local expected_status="$4"
    local headers="$5"
    local data="$6"

    echo -n "Testing: $name... "

    if [ -n "$data" ]; then
        response=$(curl -s -w "\n%{http_code}" -X "$method" "$API_URL$endpoint" \
            -H "Content-Type: application/json" \
            ${headers:+-H "$headers"} \
            -d "$data")
    else
        response=$(curl -s -w "\n%{http_code}" -X "$method" "$API_URL$endpoint" \
            ${headers:+-H "$headers"})
    fi

    status_code=$(echo "$response" | tail -n1)
    body=$(echo "$response" | sed '$d')

    if [ "$status_code" = "$expected_status" ]; then
        echo -e "${GREEN}✓ PASS${NC} (HTTP $status_code)"
        ((TESTS_PASSED++))
        return 0
    else
        echo -e "${RED}✗ FAIL${NC} (Expected: $expected_status, Got: $status_code)"
        echo "Response: $body"
        ((TESTS_FAILED++))
        return 1
    fi
}

# 1. Health Checks
echo "=== Health Checks ==="
test_endpoint "Liveness probe" "GET" "/healthz/live" "200"
test_endpoint "Readiness probe" "GET" "/healthz/ready" "200"
echo

# 2. Metrics endpoint
echo "=== Metrics ==="
test_endpoint "Prometheus metrics" "GET" "/metrics" "200"
echo

# 3. Authentication
echo "=== Authentication ==="
LOGIN_RESPONSE=$(curl -s -X POST "$API_URL/api/v1/auth/login" \
    -H "Content-Type: application/json" \
    -d "{\"email\":\"$ADMIN_EMAIL\",\"password\":\"$ADMIN_PASSWORD\"}")

ACCESS_TOKEN=$(echo "$LOGIN_RESPONSE" | grep -o '"access_token":"[^"]*"' | cut -d'"' -f4)

if [ -n "$ACCESS_TOKEN" ]; then
    echo -e "Admin login ${GREEN}✓ PASS${NC}"
    ((TESTS_PASSED++))
else
    echo -e "Admin login ${RED}✗ FAIL${NC}"
    echo "Response: $LOGIN_RESPONSE"
    ((TESTS_FAILED++))
    exit 1
fi

AUTH_HEADER="Authorization: Bearer $ACCESS_TOKEN"
echo

# 4. Categories CRUD
echo "=== Categories ==="
test_endpoint "List categories" "GET" "/api/v1/categories/" "200" "$AUTH_HEADER"
test_endpoint "List categories with pagination" "GET" "/api/v1/categories/?page=1&per_page=5" "200" "$AUTH_HEADER"

# Create category
CREATE_CAT_RESPONSE=$(curl -s -X POST "$API_URL/api/v1/categories/" \
    -H "Content-Type: application/json" \
    -H "$AUTH_HEADER" \
    -d '{"name":"Smoke Test Category","description":"Created by smoke test"}')

CATEGORY_ID=$(echo "$CREATE_CAT_RESPONSE" | grep -o '"id":[0-9]*' | head -1 | cut -d':' -f2)

if [ -n "$CATEGORY_ID" ]; then
    echo -e "Create category ${GREEN}✓ PASS${NC}"
    ((TESTS_PASSED++))

    # Get category by ID
    test_endpoint "Get category by ID" "GET" "/api/v1/categories/$CATEGORY_ID" "200" "$AUTH_HEADER"

    # Update category
    test_endpoint "Update category" "PUT" "/api/v1/categories/$CATEGORY_ID" "200" "$AUTH_HEADER" \
        '{"name":"Updated Smoke Test Category","description":"Updated"}'

    # Delete category
    test_endpoint "Delete category" "DELETE" "/api/v1/categories/$CATEGORY_ID" "204" "$AUTH_HEADER"
else
    echo -e "Create category ${RED}✗ FAIL${NC}"
    ((TESTS_FAILED++))
fi
echo

# 5. Products
echo "=== Products ==="
test_endpoint "List products" "GET" "/api/v1/products/" "200" "$AUTH_HEADER"
test_endpoint "List products with filters" "GET" "/api/v1/products/?in_stock=true&page=1&per_page=10" "200" "$AUTH_HEADER"
test_endpoint "Get product by ID" "GET" "/api/v1/products/1" "200" "$AUTH_HEADER"
echo

# 6. Suppliers
echo "=== Suppliers ==="
test_endpoint "List suppliers" "GET" "/api/v1/suppliers/" "200" "$AUTH_HEADER"
test_endpoint "List suppliers with pagination" "GET" "/api/v1/suppliers/?page=1&per_page=5" "200" "$AUTH_HEADER"
test_endpoint "Get supplier by ID" "GET" "/api/v1/suppliers/1" "200" "$AUTH_HEADER"
echo

# 7. Authorization Tests
echo "=== Authorization ==="
test_endpoint "Unauthorized access (no token)" "GET" "/api/v1/categories/" "401"
test_endpoint "Invalid endpoint" "GET" "/api/v1/nonexistent" "404"
echo

# Summary
echo "================================"
echo "Smoke Test Summary"
echo "================================"
echo -e "Tests Passed: ${GREEN}$TESTS_PASSED${NC}"
echo -e "Tests Failed: ${RED}$TESTS_FAILED${NC}"
echo "================================"

if [ $TESTS_FAILED -eq 0 ]; then
    echo -e "${GREEN}✓ All smoke tests passed!${NC}"
    exit 0
else
    echo -e "${RED}✗ Some smoke tests failed${NC}"
    exit 1
fi
