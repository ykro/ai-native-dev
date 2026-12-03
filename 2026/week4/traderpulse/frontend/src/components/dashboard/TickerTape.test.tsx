import { render, screen, waitFor, fireEvent, cleanup } from '@testing-library/react'
import { SWRConfig } from 'swr'
import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest'
import TickerTape from '@/components/dashboard/TickerTape'

// TickerTape pide /stocks/{symbol} al backend con SWR.
// En la prueba reemplazamos fetch: no hace falta backend ni red.
const MOCK_QUOTES: Record<string, { price: string; change_percent: string }> = {
    AAPL: { price: '273.81', change_percent: '0.6137%' },
    TSLA: { price: '410.5', change_percent: '-1.2500%' },
}

function mockFetch() {
    return vi.fn(async (url: string) => {
        const symbol = String(url).split('/stocks/')[1]
        const quote = MOCK_QUOTES[symbol]
        if (!quote) return { ok: false, json: async () => ({}) } as Response
        return {
            ok: true,
            json: async () => ({ realtime: { symbol, ...quote, volume: '1000' }, historical: [] }),
        } as Response
    })
}

// SWR guarda respuestas en un cache global; cada prueba usa uno vacío.
function renderTicker(onSelectSymbol?: (s: string) => void) {
    return render(
        <SWRConfig value={{ provider: () => new Map(), dedupingInterval: 0 }}>
            <TickerTape onSelectSymbol={onSelectSymbol} />
        </SWRConfig>
    )
}

describe('TickerTape', () => {
    beforeEach(() => {
        vi.stubGlobal('fetch', mockFetch())
    })

    afterEach(() => {
        // Vitest no limpia el DOM solo (globals desactivado).
        cleanup()
        vi.unstubAllGlobals()
    })

    it('muestra el símbolo con precio formateado cuando el backend responde', async () => {
        renderTicker()

        // La lista se duplica para el efecto de scroll infinito: hay 2 de cada símbolo.
        await waitFor(() => expect(screen.getAllByText('$273.81').length).toBeGreaterThan(0))
        expect(screen.getAllByText('AAPL').length).toBeGreaterThan(0)
        expect(screen.getAllByText('$410.50').length).toBeGreaterThan(0)
    })

    it('muestra el cambio porcentual en valor absoluto', async () => {
        renderTicker()

        await waitFor(() => expect(screen.getAllByText('0.61%').length).toBeGreaterThan(0))
        expect(screen.getAllByText('1.25%').length).toBeGreaterThan(0)
    })

    it('muestra solo el símbolo cuando el backend falla', async () => {
        renderTicker()

        // MSFT no está en los datos simulados: el mock responde 404.
        await waitFor(() => expect(screen.getAllByText('MSFT').length).toBeGreaterThan(0))
        expect(screen.queryByText('MSFT...')).toBeNull()
    })

    it('llama onSelectSymbol al hacer clic en un símbolo', async () => {
        const onSelect = vi.fn()
        renderTicker(onSelect)

        await waitFor(() => expect(screen.getAllByText('$273.81').length).toBeGreaterThan(0))
        const aapl = screen.getAllByText('AAPL')[0]
        fireEvent.click(aapl)
        expect(onSelect).toHaveBeenCalledWith('AAPL')
    })
})
