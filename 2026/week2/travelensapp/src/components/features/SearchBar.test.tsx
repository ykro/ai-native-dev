import { fireEvent, render, screen } from "@testing-library/react";
import { beforeEach, describe, expect, it, vi } from "vitest";
import { SearchBar } from "./SearchBar";

const push = vi.fn();
let query = "";

vi.mock("next/navigation", () => ({
  useRouter: () => ({ push }),
  useSearchParams: () => new URLSearchParams(query),
}));

describe("SearchBar", () => {
  beforeEach(() => {
    push.mockClear();
    query = "";
  });

  it("navega a /?q= con el término codificado al enviar", () => {
    render(<SearchBar />);
    const input = screen.getByPlaceholderText(/sueñas viajar/i);
    fireEvent.change(input, { target: { value: "San José" } });
    fireEvent.submit(input.closest("form")!);
    expect(push).toHaveBeenCalledWith("/?q=San%20Jos%C3%A9");
  });

  it("vuelve a / cuando el campo está vacío", () => {
    render(<SearchBar />);
    const input = screen.getByPlaceholderText(/sueñas viajar/i);
    fireEvent.change(input, { target: { value: "   " } });
    fireEvent.submit(input.closest("form")!);
    expect(push).toHaveBeenCalledWith("/");
  });

  it("muestra el término que ya viene en la URL", () => {
    query = "q=Lisboa";
    render(<SearchBar />);
    expect(screen.getByPlaceholderText(/sueñas viajar/i)).toHaveValue("Lisboa");
  });
});
