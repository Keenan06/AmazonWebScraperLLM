import streamlit as st

def render_header():
    st.title("JVZ Competitor Analysis")
    st.caption("Enter your Product Title")

def render_inputs():
    asin = st.text_input("ASIN", placeholder = "e.g. BPCX23VSAS")
    geo = st.text_input("Zip/Postal Code", placeholder = "e.g. 1057")
    domain = st.selectbox("Domain",[
        "com","ca","co.uk","co.za","de","fr","it"
    ])
    return asin.strip(), geo.strip(),domain

def main():
    st.set_page_config(page_title=" JVZ Competitor Analysis", page_icon ="🤯")
    render_header()
    asin, geo, domain = render_inputs()

    if st.button("Scrape Product") and asin:
        with st.spinner("Scraping product..."):
            st.write("Scrape")
            # TODO : scrape product
        st.success("Product scraped successfully!")

if __name__ == "__main__":
    main()