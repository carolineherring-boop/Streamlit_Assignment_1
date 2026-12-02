import base64
from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

from budget import MONTHS, STYLE_MULTIPLIERS, estimate_breakdown, find_destinations
from destinations import DESTINATIONS, VIBES

APP_DIR = Path(__file__).parent
ACCENT = "#0F766E"  # matches primaryColor in .streamlit/config.toml
CARDS_SHOWN = 6  # destination cards shown before "Show all"

STYLE_DESCRIPTIONS = {
    "Budget": "Hostels, guesthouses, and street food",
    "Mid-range": "Standard hotels and casual restaurants",
    "Comfort": "Upscale hotels and sit-down dining",
}

st.set_page_config(page_title="Trip Budget Planner", page_icon="✈️", layout="wide")


# ---------- Helpers ----------
def image_path(destination):
    """Return the full path to a destination's photo."""
    return str(APP_DIR / destination["image"])


@st.cache_data
def image_as_data_uri(relative_path):
    """Encode an image so it can be used as a CSS background."""
    encoded = base64.b64encode((APP_DIR / relative_path).read_bytes()).decode()
    return f"data:image/jpeg;base64,{encoded}"


def format_months(month_numbers):
    """Turn [4, 5, 10] into 'Apr, May, Oct'."""
    return ", ".join(MONTHS[number - 1][:3] for number in sorted(month_numbers))


def vibe_badges(vibes):
    """Show each vibe as a small gray badge."""
    return " ".join(f":gray-badge[{vibe}]" for vibe in vibes)


def money(amount):
    return f"${amount:,.0f}"


def inject_styles(hero_image_uri):
    """Add custom CSS for the header banner and destination cards."""
    st.markdown(
        f"""
<style>
/* Header banner: a photo with a dark gradient so the text stays readable */
.st-key-hero {{
    background-image: linear-gradient(100deg, rgba(8, 32, 38, 0.88) 0%, rgba(8, 32, 38, 0.55) 55%, rgba(8, 32, 38, 0.15) 100%),
                      url("{hero_image_uri}");
    background-size: cover;
    background-position: center 60%;
    border-radius: 1.25rem;
    padding: 3rem 2.5rem 2.5rem;
}}
.st-key-hero h1, .st-key-hero p, .st-key-hero span {{ color: #FFFFFF !important; }}
.st-key-hero h1 {{ font-size: 3rem; padding-bottom: 0.25rem; }}
.st-key-hero p {{ font-size: 1.1rem; max-width: 40rem; opacity: 0.95; }}
@media (max-width: 640px) {{
    .st-key-hero {{ padding: 1.75rem 1.25rem 1.25rem; }}
    .st-key-hero h1 {{ font-size: 2rem; }}
    .st-key-hero p {{ font-size: 0.95rem; }}
}}

/* Destination cards */
[class*="st-key-card-"] {{
    background: #FFFFFF;
    transition: box-shadow 0.2s ease, transform 0.2s ease;
}}
[class*="st-key-card-"]:hover {{
    box-shadow: 0 10px 28px rgba(15, 50, 50, 0.12);
    transform: translateY(-2px);
}}
[class*="st-key-card-"] img, .st-key-feature-photo img {{ border-radius: 0.6rem; }}
[class*="st-key-card-"] h3 {{ padding: 0.25rem 0 0; }}
.price {{ font-size: 1.6rem; font-weight: 700; color: {ACCENT}; line-height: 1.2; }}
.price-note {{ font-size: 0.85rem; opacity: 0.7; }}

/* Tabs: larger, bolder labels */
.stTabs [data-baseweb="tab"] p {{ font-size: 1.05rem; font-weight: 600; }}
</style>
""",
        unsafe_allow_html=True,
    )


def destination_card(match, budget, key):
    """Show one matching destination as a card with a photo."""
    destination = match["destination"]
    with st.container(border=True, key=key):
        st.image(image_path(destination), width="stretch")
        st.subheader(destination["name"], anchor=False)
        st.caption(destination["country"])
        st.markdown(
            f'<div class="price">{money(match["total"])}</div>'
            f'<div class="price-note">{money(budget - match["total"])} left of your budget</div>',
            unsafe_allow_html=True,
        )
        st.progress(min(match["budget_used"], 1.0), text=f"Uses {match['budget_used']:.0%} of your budget")
        badges = vibe_badges(destination["vibes"])
        if match["in_season"]:
            badges = ":green-badge[:material/wb_sunny: In season] " + badges
        st.markdown(badges)
        st.caption(f"Best months: {format_months(destination['best_months'])}")


# ---------- Page setup ----------
inject_styles(image_as_data_uri("images/cancun.jpg"))

with st.container(key="hero"):
    st.title("Trip Budget Planner", anchor=False)
    st.write(
        "Find trips that fit your wallet. See which destinations your budget can reach, "
        "or get a cost estimate for a place you already have in mind."
    )
    st.caption("Prices are approximate planning estimates in US dollars, with round-trip flights from New York City.")

# ---------- Sidebar: travel style ----------
with st.sidebar:
    st.header("✈️ Your travel style")
    style = st.radio(
        "How do you like to travel?",
        list(STYLE_MULTIPLIERS),
        index=1,
        captions=[
            f"{multiplier}× hotel and food · {STYLE_DESCRIPTIONS[name]}"
            for name, multiplier in STYLE_MULTIPLIERS.items()
        ],
        help="Travel style scales hotel and food costs. Flights and activities stay the same.",
    )
    st.divider()
    st.markdown("**How estimates work**")
    st.caption(
        "Flight + hotel per night × nights + (food + activities) per day × days. "
        "A trip of N nights has N + 1 days."
    )

find_tab, estimate_tab = st.tabs([":material/travel_explore: Where can I go?", ":material/calculate: What will this cost?"])

# ---------- Mode 1: Where can I go? ----------
with find_tab:
    st.subheader("Where can I go?", anchor=False)
    st.write("Set your budget and trip length to see every destination that fits.")

    with st.container(border=True):
        col1, col2 = st.columns(2, gap="large")
        with col1:
            budget = st.slider(
                "Total budget (USD)", min_value=500, max_value=10000, value=2500, step=100, format="$%d"
            )
            nights = st.number_input("Number of nights", min_value=1, max_value=21, value=5, step=1)
        with col2:
            month_choice = st.selectbox("Travel month (optional)", ["Any month"] + MONTHS)
            chosen_vibes = st.multiselect(
                "Vibe (optional)", VIBES, placeholder="Any vibe", help="Show places that match at least one vibe."
            )
        sort_choice = st.radio(
            "Sort results by",
            ["Best use of budget", "Cheapest first", "Best season first"],
            horizontal=True,
            help="'Best use of budget' shows the trips that use the most of your budget without going over.",
        )

    month_number = None if month_choice == "Any month" else MONTHS.index(month_choice) + 1
    matches = find_destinations(DESTINATIONS, budget, nights, style, month_number, chosen_vibes)

    if sort_choice == "Best use of budget":
        matches.sort(key=lambda match: match["budget_used"], reverse=True)
    elif sort_choice == "Cheapest first":
        matches.sort(key=lambda match: match["total"])
    else:
        matches.sort(key=lambda match: (not match["in_season"], -match["budget_used"]))

    if not matches:
        st.warning(
            f"No destinations fit {money(budget)} for {nights} nights with a {style} travel style. "
            "Try raising your budget, shortening the trip, choosing a cheaper travel style, or removing vibe filters.",
            icon=":material/search_off:",
        )
    else:
        cheapest = min(matches, key=lambda match: match["total"])
        stat1, stat2, stat3 = st.columns(3)
        stat1.metric("Destinations that fit", f"{len(matches)} of {len(DESTINATIONS)}", border=True)
        stat2.metric(
            "Top pick", matches[0]["destination"]["name"], border=True,
            help="The first result for your chosen sort order.",
        )
        stat3.metric(
            "Cheapest trip", money(cheapest["total"]), border=True,
            help=f"{cheapest['destination']['name']}, {cheapest['destination']['country']}",
        )

        show_all = len(matches) > CARDS_SHOWN and st.toggle(f"Show all {len(matches)} destinations")
        shown = matches if show_all else matches[:CARDS_SHOWN]

        columns = st.columns(3, gap="medium")
        for index, match in enumerate(shown):
            with columns[index % 3]:
                destination_card(match, budget, key=f"card-{index}")

        with st.expander(f"Compare all {len(matches)} matches in a table"):
            rows = [
                {
                    "Destination": match["destination"]["name"],
                    "Country": match["destination"]["country"],
                    "Estimated total": match["total"],
                    "Left over": budget - match["total"],
                    "Budget used": match["budget_used"],
                    "Best months": format_months(match["destination"]["best_months"]),
                    "In season": "Yes" if match["in_season"] else ("No" if month_number else "—"),
                    "Vibes": ", ".join(match["destination"]["vibes"]),
                }
                for match in matches
            ]
            st.dataframe(
                pd.DataFrame(rows),
                hide_index=True,
                width="stretch",
                column_config={
                    "Estimated total": st.column_config.NumberColumn(format="$%.0f"),
                    "Left over": st.column_config.NumberColumn(format="$%.0f"),
                    "Budget used": st.column_config.ProgressColumn(format="percent", min_value=0, max_value=1),
                },
            )

# ---------- Mode 2: What will this cost? ----------
with estimate_tab:
    st.subheader("What will this cost?", anchor=False)
    st.write("Pick a destination and trip length to see an estimated budget by category.")

    with st.container(border=True):
        col1, col2 = st.columns(2, gap="large")
        with col1:
            labels = {f"{d['name']}, {d['country']}": d for d in DESTINATIONS}
            chosen_label = st.selectbox("Destination", sorted(labels))
            destination = labels[chosen_label]
        with col2:
            trip_nights = st.slider("Number of nights", min_value=1, max_value=21, value=5, key="estimate_nights")

    breakdown = estimate_breakdown(destination, trip_nights, style)
    total = sum(breakdown.values())
    days = trip_nights + 1

    photo_col, info_col = st.columns([3, 2], gap="large")
    with photo_col:
        with st.container(key="feature-photo"):
            st.image(image_path(destination), width="stretch")
            st.caption(f"Photo: {destination['photo_credit']}, via Wikimedia Commons")
    with info_col:
        st.header(destination["name"], anchor=False)
        st.caption(destination["country"])
        st.markdown(vibe_badges(destination["vibes"]))
        metric1, metric2 = st.columns(2)
        metric1.metric("Estimated total", money(total), border=True)
        metric2.metric("Per day", money(total / days), border=True, help=f"{trip_nights} nights = {days} days")
        st.markdown(
            f":material/wb_sunny: **Best time to visit:** {format_months(destination['best_months'])}  \n"
            f":material/hotel: **Travel style:** {style} ({STYLE_MULTIPLIERS[style]}× hotel and food)"
        )

    breakdown_df = pd.DataFrame({"Category": list(breakdown), "Cost": list(breakdown.values())})
    breakdown_df["Share of total"] = breakdown_df["Cost"] / total

    chart_col, table_col = st.columns([3, 2], gap="large")
    with chart_col:
        st.markdown("#### Cost by category")
        bars = (
            alt.Chart(breakdown_df)
            .mark_bar(color=ACCENT, cornerRadiusEnd=4, height=30)
            .encode(
                x=alt.X("Cost:Q", title="Estimated cost (USD)", axis=alt.Axis(format="$,.0f", grid=False)),
                y=alt.Y("Category:N", sort="-x", title=None),
                tooltip=[
                    alt.Tooltip("Category:N"),
                    alt.Tooltip("Cost:Q", format="$,.0f"),
                    alt.Tooltip("Share of total:Q", format=".0%"),
                ],
            )
        )
        value_labels = bars.mark_text(align="left", dx=6, color="#52514E").encode(
            text=alt.Text("Cost:Q", format="$,.0f")
        )
        st.altair_chart((bars + value_labels).properties(height=230), width="stretch")
    with table_col:
        st.markdown("#### Breakdown")
        st.dataframe(
            breakdown_df.sort_values("Cost", ascending=False),
            hide_index=True,
            width="stretch",
            column_config={
                "Cost": st.column_config.NumberColumn(format="$%.0f"),
                "Share of total": st.column_config.NumberColumn(format="percent"),
            },
        )

    multiplier = STYLE_MULTIPLIERS[style]
    with st.expander("How is this calculated?", icon=":material/info:"):
        st.markdown(
            f"""
- **Flight:** round trip from NYC = {money(destination['flight'])}
- **Lodging:** ${destination['hotel_per_night']} per night × {trip_nights} nights × {multiplier} ({style}) = {money(breakdown['Lodging'])}
- **Food:** ${destination['food_per_day']} per day × {multiplier} ({style}) × {days} days = {money(breakdown['Food'])}
- **Activities:** ${destination['activities_per_day']} per day × {days} days = {money(breakdown['Activities'])}
"""
        )

# ---------- Footer ----------
st.divider()
st.caption(
    "Destination photos are from Wikimedia Commons and used under Creative Commons or public domain licenses. "
    "Full credits are in `images/CREDITS.md`."
)
