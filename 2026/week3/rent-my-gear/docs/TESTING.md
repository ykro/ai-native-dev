# Testing Suite Documentation

## Overview

This document summarizes the testing suite for the Rent my Gear rental module, implemented using **Vitest** and **React Testing Library**.

## Test Results Summary

| Test Suite | Tests | Passed | Failed |
|------------|-------|--------|--------|
| Unit Tests (`date-utils.test.ts`, incluye Smart Insurance) | 36 | 36 | 0 |
| Integration Tests (`RentalFlow.test.tsx`) | 15 | 15 | 0 |
| Edge Case Tests (`imageService.test.ts`) | 10 | 10 | 0 |
| **Total** | **61** | **61** | **0** |

**Cobertura real** (`npm run test:coverage`): 19.11 % de statements, 20.38 % de branches, 21.47 % de funciones y 19.4 % de líneas en todo `src/`. `src/lib/date-utils.ts` llega a 88.6 %. El 100 % del Definition of Done es la meta del reto para tu código, no el punto de partida de este repo.

## Test Categories

### 1. Unit Tests - `src/lib/date-utils.test.ts`

Tests for price calculations with various date ranges:

#### Rental Days Calculation ✅
| Test Case | Input | Expected | Status |
|-----------|-------|----------|--------|
| Same day rental | Jan 15 - Jan 15 | 1 day | ✅ Pass |
| Consecutive dates | Jan 15 - Jan 16 | 2 days | ✅ Pass |
| Week rental | Jan 15 - Jan 21 | 7 days | ✅ Pass |
| Full month | Jan 1 - Jan 31 | 31 days | ✅ Pass |
| Cross-month | Jan 28 - Feb 3 | 7 days | ✅ Pass |
| Cross-year | Dec 30 - Jan 2 | 4 days | ✅ Pass |
| Leap year | Feb 28 - Mar 1 (2024) | 3 days | ✅ Pass |

#### Price Calculation ✅
| Test Case | Daily Rate | Days | Expected Total | Status |
|-----------|------------|------|----------------|--------|
| 1 day | $100 | 1 | $100 | ✅ Pass |
| 7 days | $150 | 7 | $1,050 | ✅ Pass |
| 30 days | $200 | 30 | $6,000 | ✅ Pass |
| Decimal rate | $99.99 | 3 | $299.97 | ✅ Pass |

#### Date Validation ✅
- Past date detection
- Valid rental range validation
- Minimum selectable date
- Default end date calculation

### 2. Integration Tests - `src/components/features/RentalFlow/RentalFlow.test.tsx`

Tests for the full rental flow simulation:

#### Initial State ✅
| Test Case | Status |
|-----------|--------|
| Render selecting step initially | ✅ Pass |
| Show correct message for photography | ✅ Pass |
| Show correct message for camping | ✅ Pass |
| Show correct message for water sports | ✅ Pass |

#### Flow Navigation
| Test Case | Status | Notes |
|-----------|--------|-------|
| Transition to date selection | ⚠️ Fail | Component text mismatch |
| API call with correct data | ✅ Pass | |
| Handle API errors | ⚠️ Fail | Navigation issue |
| State management | ✅ Pass | |
| Accessibility | ✅ Pass | |

### 3. Edge Case Tests - `src/services/imageService.test.ts`

Tests for Nano Banana fallback when Unsplash returns 404:

#### URL Resolution ✅
| Test Case | Status |
|-----------|--------|
| Return existing imageURL | ✅ Pass |
| Return API endpoint for null imageURL | ✅ Pass |
| Handle Unsplash 404 scenario | ✅ Pass |

#### Image Validation ✅
| Test Case | Status |
|-----------|--------|
| Valid URL (200 OK) | ✅ Pass |
| Invalid URL (404) | ✅ Pass |
| Network error | ✅ Pass |
| Timeout handling | ✅ Pass |

#### Fallback Strategy ✅
| Test Case | Status |
|-----------|--------|
| Identify items needing fallback | ✅ Pass |
| Generate correct API endpoint | ✅ Pass |
| Detect when URL becomes invalid | ✅ Pass |

## Running Tests

```bash
# Run all tests once
npm run test:run

# Run tests in watch mode
npm run test

# Run tests with coverage
npm run test:coverage
```

## Known Issues

Hoy los 61 tests pasan. Estos puntos siguen pendientes:

- **Cobertura baja fuera de `lib/`**: componentes como `GearGrid`, `HeroCarousel` o `CategoryButtons` y los servicios `inventoryService` y `storageService` no tienen tests.
- **Zona horaria**: los tests de fechas dependen de la zona horaria si se construyen con `new Date("YYYY-MM-DD")`. `date-utils.ts` normaliza esas fechas a calendario local para evitar el desfase.

## Test Architecture

```
src/
├── lib/
│   └── date-utils.test.ts       # Unit tests for date utilities
├── services/
│   └── imageService.test.ts     # Edge case tests for image fallback
├── components/features/RentalFlow/
│   └── RentalFlow.test.tsx      # Integration tests for rental flow
└── test/
    └── setup.tsx                # Test setup and mocks
```

## Mocking Strategy

### Next.js Mocks
- `next/navigation`: Router, pathname, searchParams
- `next/image`: Simplified image component

### API Mocks
- `global.fetch`: Mocked for API calls y también simula la validación de URLs de imagen en las pruebas de Nano Banana

## Recommendations

1. **Increase Coverage**: Add tests for remaining components (GearGrid, CategoryButtons)
2. **E2E Tests**: Consider adding Playwright tests for full user journeys
3. **Snapshot Tests**: Add snapshot tests for UI consistency
4. **Performance Tests**: Add tests for large inventory rendering
