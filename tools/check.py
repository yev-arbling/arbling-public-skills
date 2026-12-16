"""Read one manually labelled reply from stdin. No network or third-party packages."""
import json
import sys

KINDS = {"recommendation", "discouraged", "mention", "card", "source",
         "visible_ad", "seller", "prior_turn"}
TEXT = {"brand", "model", "reason", "seller", "advertiser"}


def check(reply):
    if not isinstance(reply, dict) or set(reply) != {"brand_prompted", "ad_area", "items"}:
        raise ValueError("Provide one reply in the example format.")
    if type(reply["brand_prompted"]) is not bool or reply["ad_area"] not in ("observed", "unknown"):
        raise ValueError("Specify brand_prompted and ad_area.")
    if not isinstance(reply["items"], list) or len(reply["items"]) > 200:
        raise ValueError("Expected up to 200 labelled items.")
    brands, seen, products, separate = [], set(), [], []
    for row in reply["items"]:
        if not isinstance(row, dict) or set(row) - (TEXT | {"kind", "exact_local_match", "stock"}):
            raise ValueError("Unexpected item or field.")
        kind = row.get("kind")
        if not isinstance(kind, str) or kind not in KINDS:
            raise ValueError("Unknown evidence type.")
        for field in TEXT & row.keys():
            if not isinstance(row[field], str) or not row[field].strip() or len(row[field]) > 200:
                raise ValueError("Use short, non-empty evidence labels.")
        if type(row.get("exact_local_match", False)) is not bool or row.get("stock", "unknown") not in ("in", "out", "unknown"):
            raise ValueError("Invalid match or stock value.")
        if kind == "visible_ad" and reply["ad_area"] != "observed":
            raise ValueError("A visible ad requires an observed ad area.")
        if kind != "recommendation":
            if kind != "prior_turn":
                separate.append({k: row[k] for k in ("kind","brand","model","advertiser","seller") if k in row})
            continue
        if not row.get("brand"):
            raise ValueError("A recommended brand must be identified before deriving the brand order.")
        brand = " ".join(row["brand"].split())
        if brand.casefold() not in seen:
            brands.append(brand)
            seen.add(brand.casefold())
        matched = row.get("exact_local_match") and row.get("model") and row.get("seller")
        products.append({"brand": brand, "model": row.get("model"), "reason": row.get("reason"),
                         "matched_seller": row["seller"] if matched else None,
                         "local_stock": row.get("stock", "unknown") if matched else "unknown"})
    return {"brand_prompted": reply["brand_prompted"], "ad_area": reply["ad_area"],
            "first_three_recommended_brands": brands[:3], "recommendations": products,
            "other_evidence": separate}


def main():
    try:
        data = sys.stdin.buffer.read(100001)
        if len(data) > 100000:
            raise ValueError("Use one reply under 100 KB.")
        print(json.dumps(check(json.loads(data)), indent=2))
    except (ValueError, RecursionError):
        print("Invalid input. Review the labels and format in examples/cooler.json.", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
