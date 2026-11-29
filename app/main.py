from fastapi import FastAPI, HTTPException

app = FastAPI()


# Pure business logic (good for Unit Tests)
def calculate_discount(price: float, percent: float) -> float:
    if price < 0 or not (0 <= percent <= 100):
        raise ValueError("Invalid price or discount percent")
    return round(price * (1 - percent / 100), 2)


@app.get("/health")
def health():
    return {"status": "Tout est bon"}


@app.get("/discount")
def get_discount(price: float, percent: float):
    try:
        final_price = calculate_discount(price, percent)
        print(
            f"Calculated Price Original, Percent and Final: original={price}, percent={percent}, final={final_price}"
        )
        return {"original": price, "percent": percent, "final": final_price}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
