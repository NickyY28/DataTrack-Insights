import plotly.express as px
import seaborn as sns
import streamlit as st
df = sns.load_dataset("car_crashes")
print(df)
st.title("Explore the insights of Car Crash Dataset here🚗")
st.sidebar.subheader("Filter options")
state = st.sidebar.multiselect("Select a state", df["abbrev"].unique(),default=df["abbrev"].unique())
filtered_df = df[df["abbrev"].isin(state)]
st.dataframe(filtered_df)

# Crash Distribution by State
fig = px.sunburst(
    filtered_df,
    path=["abbrev"],  #Har circle ek hi column (abbrev) ko represent karega.
    values="total", #Total crashes ko represent karega.
    title="Crash Distribution"
)
st.plotly_chart(fig)
st.markdown("**Note:** The sunburst chart above illustrates the distribution of car crashes across different states, with each segment representing the total number of crashes in that state.")


fig2 = px.bar(
    filtered_df, x='speeding', y='alcohol',
    title='Speeding vs Alcohol-related Crashes',
    labels={'speeding':'Number of Speeding Crashes', 'alcohol':'Number of Alcohol-related Crashes'},
    color='abbrev',
    color_discrete_sequence=px.colors.qualitative.Pastel
)
st.plotly_chart(fig2)
st.markdown("**Note:** The bar chart above examines the relationship between speeding-related crashes and alcohol-related crashes across different states. Each bar represents a state, showing how these two factors correlate in car crash incidents.")


fig3 = px.density_contour(
    filtered_df,
    x="speeding",
    y="alcohol",
    title="Density Contour: Speeding vs Alcohol Involvement",
)
fig3.update_layout(
    xaxis_title="Speeding (per billion miles)",
    yaxis_title="Alcohol Involvement (per billion miles)"
)
st.plotly_chart(fig3)
st.markdown("**Note:** The density contour plot above visualizes the relationship between speeding and alcohol involvement in car crashes. The contours indicate areas with higher concentrations of crashes, helping to identify patterns between these two factors.")


fig4 = px.scatter(filtered_df, x='ins_premium', y='ins_losses',
                  title='Insurance Premium vs Insurance Losses',
                    color='abbrev',
                    color_discrete_sequence=px.colors.qualitative.Dark24
                    )
st.plotly_chart(fig4)
st.markdown("**Note:** The scatter plot above explores the relationship between insurance premiums and insurance losses across different states. Each point represents a state, allowing for analysis of how premiums correlate with losses in car crash incidents.")


fig5 = px.bar(filtered_df, x = 'abbrev', y='total',
              title="States VS Car Crashes",)
fig5.update_layout(
    xaxis_title="State",
    yaxis_title="Crash Rate (per billion miles)",
)
st.plotly_chart(fig5)
st.markdown("**Note:** The bar chart above displays the total number of car crashes for each state, allowing for a comparison of crash rates across different regions.")