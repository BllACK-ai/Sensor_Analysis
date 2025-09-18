import streamlit as st 
import pandas as pd
import datetime
import plotly.express as px

st.title("IOT Sensor Reading")

uploaded = st.file_uploader("your file", type =["csv"])
if uploaded:
    import pandas as pd
    data = pd.read_csv(uploaded)
    st.dataframe(data)
    data["Event_Time_Stamp"] = pd.to_datetime(data["Event_Time_Stamp"])
    data = data.set_index("Event_Time_Stamp")
    st.write("This dataset contains readings from sensors monitoring environmental and activity-based parameters, including temperature, humidity, motion, and light intensity. The purpose of this analysis is to explore relationships between these variables, identify trends, and draw insights into how changes in environmental conditions may influence sensor activity.")
    
    #value counts section
    choice_val_cont = st.selectbox("select value counts", ["Device", "Light(bool)", "Motion(bool)"])
    if choice_val_cont == "Device":
        st.subheader("Device Value Counts usage")
        st.bar_chart(data["Device"].value_counts())
        
        st.write("""As we can see from the bar chart above, this shows 
                 the value count of each sensor tracking activity and 
                 we can see that just how active each sensro has been and also in figure.""")
    if choice_val_cont == "Light(bool)":
        st.subheader("Light detection value counts")
        st.bar_chart(data["Light(bool)"].value_counts())
        
    if choice_val_cont == "Motion(bool)":
        st.subheader("Motion detection value counts")
        st.bar_chart(data["Motion(bool)"].value_counts())
        
    #Parameter variation per device
    resampled = data.groupby("Device").resample("1H").mean()
    variation_per_device = st.selectbox("Choose parameter to compare", ["carbon_monoxide(ppm(%))", "Humidity(%)", "Temperature(Celcius)", "Light(bool)", "Motion(bool)"])
    
    if variation_per_device == "carbon_monoxide(ppm(%))":
        pivoted_co = resampled.reset_index().pivot(
            columns = "Device",
            values = "carbon_monoxide(ppm(%))",
            index = "Event_Time_Stamp"
        )
        
        
        st.write("Carbon Monoxide Activity Trend per Device")
        st.line_chart(pivoted_co)
        var = st.selectbox("select sensor", ["00:0f:00:70:91:0a", "b8:27:eb:bf:9d:51", "1c:bf:ce:15:ec:4d"])
        if var == "00:0f:00:70:91:0a":
            st.write("""From the above chart we can see the CO detection variation amongst
                    the devices. We notice sensor: 00:0f:00:70:91:0a having a spike on
                    the evening of Sunday 12 of july with 545(%) increment from 0.002(ppm(%))
                    to 0.0129(ppm(%)) and then a significant drop from 0.0129(pPm(%)) to 0.004(ppm(%))
                    which is a −68.91(%) drop from what is was... this behevior signifies three things""")
            
            st.markdown("""
                        - A significant but temporary spike in CO concentration.
                        - Possibly tied to a short-term event (combustion activity, ventilation change).
                        - Leaving behind a slightly higher baseline than the starting level.
                        """)
            
            st.write("After which the sensor experiences various CO spikes in the enviroment, and even going below 0.002(ppm(%))")
        
        elif var == "b8:27:eb:bf:9d:51":
            st.write("""
                     00:0f:00:70:91:0a records a more steady trend of CO with
                     little spikes here and there, describing the second mild fluctuations (0.005–0.008) that suggest 
                     normal background variation rather than a sudden emission event...likely occurrence”
                     """)
            st.markdown("""
                        - Small and steady variations (only about a 60(%) increase from lowest to highest).
                        - Looks like normal background variation or slow buildup/clear-out cycles.
                        - Stable, mild oscillations, suggesting no big disturbance, but possibly 
                        small ongoing emissions or sensor sensitivity to airflow/ventilation changes.
                        """)
            
        elif var == "1c:bf:ce:15:ec:4d":
            st.write("""this sensor exhibited only minor fluctuations between 0.0037 
                     and 0.005, indicating stable background levels with no significant
                     CO emission events""")
            
            st.markdown("""
                        - So it’s small, short-range oscillations with no sharp spike.""")
            
    elif variation_per_device == "Humidity(%)":
        
        pivoted_hum = resampled.reset_index().pivot(
            columns = "Device",
            values = "Humidity(%)",
            index = "Event_Time_Stamp"
        )
        st.write("Humidity Trend per Device")
        st.line_chart(pivoted_hum)
        humid_choice = st.selectbox("select sensor", ["00:0f:00:70:91:0a", "b8:27:eb:bf:9d:51", "1c:bf:ce:15:ec:4d"])
        if humid_choice == "00:0f:00:70:91:0a":
            st.write("""
                     Sensor 00:0f:00:70:91:0a maintains a steady oscillation between 76 percent humidity
                     and 80 percent humidity thoughout 8 days time frame signifying a considerable high
                     humidity and telling us that the air was very humid and damp and most likely
                     because of water vapor. what this could mean for your engine enviorment
                     """)
            
            st.markdown("""
                      - Risk of  Electronics corrosion, short circuit, or degraded performance with time
                      - Increased chance of machine rust occurence or material swelling 
                      - Could mean this sensor is close to a water source 
                      - Air dehumidfier or air conditioning is most likely malfunctioning  
                      """)
            
            st.subheader("practical Solution")
            
            st.markdown("""
                        - Improve ventilation around machine areas so as to prevent possibilities of rusting and malfunctioning 
                        - Apply coating to circuit coard if they're exposed
                        - Setting a humdity threshhold alarm for when humidity crosses 70(%), should trigger a warning 
                        """)
            
        if humid_choice == "b8:27:eb:bf:9d:51":
            st.write("""
                     “The sensor readings demonstrated a fluctuating pattern, initially
                     dropping to around 45%, then climbing back up to approximately 57%, 
                     before returning toward 50%. This back-and-forth oscillation suggests that
                     the system is not fully stable but is instead responding dynamically to underlying
                     conditions. The variation could indicate environmental changes, sensor sensitivity 
                     to minor disturbances, or the presence of noise in the measurements. Despite these fluctuations,
                     the readings consistently return toward the mid-point of around 50%, which may represent the system’s 
                     equilibrium or baseline operating level. Such behavior highlights the importance of monitoring for
                     trends over time, as repeated oscillations of this nature could either normalize
                     as part of expected variability or escalate to indicate potential faults, 
                     inefficiencies, or calibration needs in the sensor or the system it monitors.”
                     """)
            
            st.subheader("The range of this sensor reading would mean")
            st.markdown("- Humidity is at a more mid range and can be comfortable for machine equipment, circuit boards etc")
                
        if humid_choice == "1c:bf:ce:15:ec:4d":
            st.write("""
                     The third sensor displayed considerable variation in humidity,
                     beginning at 80% before dropping to 50%, then fluctuating between
                     60% and 50%, spiking sharply to 90%, and later declining through
                     70% and 60% before ending at 75%. This wide range (50%–90%) suggests
                     unstable conditions or possible sensor sensitivity issues, with 
                     recurring dips to 50% pointing to a potential baseline, while the final 
                     rise to 75% may indicate a shift toward higher ambient moisture levels.
                     """)
            
            st.markdown("""
                        - Sustained high humidity could promote mold growth or corrosion of equipment.
                        - Fluctuations may lead to inconsistent performance of systems dependent on stable humidity.
                        - Sensor may require calibration or validation to rule out measurement drift.
                        - Monitoring external factors (weather, ventilation, leaks) could help identify root causes.
                        """)
            
            
    elif variation_per_device == "Temperature(Celcius)":
        pivoted_tempt = resampled.reset_index().pivot(
            columns = "Device",
            values = "Temperature(Celcius)",
            index = "Event_Time_Stamp"
        )
        st.write("Temperature Trend per Device")
        st.line_chart(pivoted_tempt)
        tempt_choice = st.selectbox("select sensor", ["1c:bf:ce:15:ec:4d", "b8:27:eb:bf:9d:51", "00:0f:00:70:91:0a"])
        if tempt_choice == "1c:bf:ce:15:ec:4d":
            
            st.markdown("""
                        - Temperature readings fluctuated between 25 °C and 30 °C, showing a narrow variation range.
                        - The back-and-forth pattern suggests short-term environmental changes rather than extreme shifts.
                        - The range (25–30 °C) remains within a normal and stable operating window for most systems. 
                        """)
            st.subheader("Possible Outcome")
            st.markdown("""
                        - Indicates stable ambient conditions with minor fluctuations.
                        - Low risk of thermal stress on equipment or processes.
                        - Continued monitoring is recommended to confirm that the variation stays within acceptable limits.
                        """)
        
        if tempt_choice == "b8:27:eb:bf:9d:51":
            st.markdown("""
                        - Temperature readings remained consistently between 22 °C and 23 °C.
                        - The very narrow range indicates a stable and controlled environment.
                        - Minimal fluctuation suggests the sensor is functioning reliably without major external disturbances.
                        """)
            
            st.subheader("Possible Outcome")
            st.markdown("""
                        - Stable conditions reduce the risk of thermal stress on equipment.
                        - Environment appears well-regulated, which is favorable for sensitive operations.
                        - Continuous stability may confirm that no immediate intervention is required.
                        
                        """)
        
        if tempt_choice == "00:0f:00:70:91:0a":
            st.markdown("""
                        - Temperature readings remained consistently between 19 °C and 21 °C.
                        - The very narrow range indicates a stable and controlled environment.
                        - Minimal fluctuation suggests the sensor is functioning reliably without major external disturbances.
                        """)
            
            st.subheader("Possible Outcome")
            st.markdown("""
                        - Stable conditions reduce the risk of thermal stress on equipment.
                        - Environment appears well-regulated, which is favorable for sensitive operations.
                        - Continuous stability may confirm that no immediate intervention is required.
                        
                        """)
    
    elif variation_per_device == "Light(bool)":
        pivoted_lit = resampled.reset_index().pivot(
            columns = "Device",
            values = "Light(bool)",
            index = "Event_Time_Stamp"
        )
        light_counts = pivoted_lit.sum().reset_index()
        light_counts.columns = ["Device", "Count"]
        fig = px.pie(light_counts, names="Device", values="Count", title="Light Activity Trend per Device")
        st.plotly_chart(fig)
        
        st.subheader("Observation")
        st.write("""
                 Based on the pie chart above, we can observe the following
                 """)
        st.markdown("""
                    - sensor 00:0f:00:70:91:0a contributes minimally (3.01%), while Sensor
                    - sensor b8:27:eb:bf:9d:51 has the least activity (1.47%).
                    - sensor 1c:bf:ce:15:ec:4d dominates light detection, accounting for 95.5% of all recorded events.
                    """)
        st.subheader("Insight")
        st.markdown("""
                    - This imbalance suggests that Sensor 1c:bf:ce:15:ec:4d is either positioned
                    in a much brighter environment, more sensitive, or capturing
                    the majority of the lighting events compared to the others.
                    
                    - The low percentages for b8:27:eb:bf:9d:51 and 00:0f:00:70:91:0a may indicate that those areas
                    experience less lighting activity, or their sensors might require
                    calibration/validation or that they are not light detecting sensors per say.
                    
                    - in the worst case, they may not be functioning correctly, only
                    reporting noise-level values (hence the tiny percentages) and may be faulty.
                    """)
    elif variation_per_device == "Motion(bool)":
        pivoted_motion = resampled.reset_index().pivot(
            columns = "Device",
            values = "Motion(bool)",
            index = "Event_Time_Stamp"
        )
        
        motion = pivoted_motion.sum().reset_index()
        motion.columns = ["Device", "Counts"]
        fig = px.pie(motion, names = "Device", values = "Counts", title = "Motion Activity Trend per Device")
        st.plotly_chart(fig)
        st.subheader("Observation")
        st.markdown("""
                 - Sensor 1c:bf:ce:15:ec:4d detected the majority of motion events (80%), showing
                 it is the most active in terms of motion capture.
                 
                 - Sensor b8:27:eb:bf:9d:51 followed with a notable share (19.4%), meaning
                 it also plays a significant role but still far behind Sensor 1c:bf:ce:15:ec:4d.
                 
                 - Sensor 00:0f:00:70:91:0a detected almost no motion (0.656%), which may suggest
                 very limited activity in its location, possible obstruction, or
                 reduced sensor sensitivity.
                 
                 """)
            
    st.subheader("""
             To show relationship between parameter, knowing how they effect each other
             """)
   
    Correlations = st.selectbox("Select Correlation", ["Tempt/Humidity", "Smoke/CO/LPG", "Gas/Humidity"])
            
    if Correlations == "Smoke/CO/LPG":
        chart = resampled.groupby("Device")[["carbon_monoxide(ppm(%))", "Smoke(ppm(%))", "Liquid_Petroleum_Gas(ppm(%))"]].corr()
        st.table(chart)
        st.write("""
                    The correlation analysis of the LPG, CO, and Smoke
                    sensor readings shows values of 1.0 and 0.999,
                    indicating an almost perfect positive correlation 
                    among the three variables
                    """)
        st.subheader("Insight:")
        st.write("""
                    This means that the sensors respond in a 
                    highly synchronized manner — when LPG levels increase 
                    or decrease, CO and Smoke levels follow nearly the same 
                    trend. Such strong correlation suggests that these gases are 
                    either being detected from the same source/event or that the
                    sensors are highly sensitive to similar environmental conditions.
                    """)
            
        st.markdown("""
                    - This redundancy can help confirm the reliability of detections since multiple sensors are capturing the same trend.
                    - However, because the signals are nearly identical, using all three together for prediction or classification may 
                    not add much new information (multicollinearity). One sensor might serve as a proxy for the others, simplifying 
                    future analysis or system design.
                    """)
        
      
    if Correlations == "Tempt/Humidity":
        charts = resampled.groupby("Device")[["Temperature(Celcius)","Humidity(%)"]].corr()
        st.table(charts)
        st.markdown("""
                    - For sensor 00:0f:00:70:91:0a: The correlation coefficient of 0.48
                    between the two variables Tempterature and Humidity indicates a moderate positive relationship. 
                    This means that as one variable increases, the other tends to increase 
                    as well, but the relationship is not very strong or consistent.
                    
                    - For sensor 1c:bf:ce:15:ec:4d: The correlation value of -0.4288 indicates
                    a moderate negative relationship between the temperature and Humidity.
                    This means that as one variable tends to increase, the other generally
                    decreases, but not in a perfectly consistent way.
                    
                    - For sensor b8:27:eb:bf:9d:51: This means that as temperature increases,
                    humidity tends to decrease, and vice versa. The relationship isn’t perfect,
                    but there is a clear trend suggesting that the two variables often move in
                    opposite directions.
                    """)
    if Correlations == "Gas/Humidity":
        tables = resampled.groupby("Device")[["carbon_monoxide(ppm(%))", "Humidity(%)"]].corr()
        st.table(tables)
        
        st.write("""
                 The correlation analysis between gas concentration and humidity across 
                 the three sensors shows a negative relationship overall, meaning as humidity
                 increases, gas readings tend to decrease, although the strength of this effect varies by sensor.
                 """)
        
        st.markdown("""
                    - Sensor 00:0f:00:70:91:0a (-0.3148) → Shows a moderate negative correlation, suggesting that humidity
                    has a noticeable but not very strong inverse effect on gas readings.
                    
                    - Sensor 1c:bf:ce:15:ec:4d (-0.3252) → Has the strongest negative correlation among the three,
                    indicating it is the most responsive to changes in humidity relative to gas levels.
                    
                    - Sensor b8:27:eb:bf:9d:51 (-0.09) → Displays only a very weak negative correlation, implying humidity
                    has little effect on its gas readings, or its readings may be influenced by other environmental
                    factors.
                    """)
        st.subheader("Summary Insight:")
        st.write("""
                 While all sensors suggest an inverse relationship between humidity and gas
                 concentration, Sensors 00:0f:00:70:91:0a and 1c:bf:ce:15:ec:4d show a more consistent trend, whereas Sensor 
                 b8:27:eb:bf:9d:51 appears less sensitive. This could reflect differences in sensor calibration,
                 placement, or environmental conditions affecting Sensor b8:27:eb:bf:9d:51.
                 """)
        
    summary = st.button("Summary")
    if summary:
        st.write("""
                 Although the sensors used in this study are not identical,
                 the analysis still reveals consistent environmental patterns 
                 worth noting. Repeated trends — such as the inverse relationship between 
                 gas and humidity and the dominant temperature–humidity behaviour observed 
                 in two out of three sensors — suggest real environmental dynamics across the
                 monitored spaces. However, absolute values should be interpreted with caution 
                 because device-to-device variability (differences in calibration, sensitivity,
                 and placement) can influence magnitude. Therefore, conclusions focus on relative
                 trends and reproducible patterns rather than exact thresholds. These findings support
                 practical recommendations (improved ventilation, targeted calibration, and prioritized monitoring)
                 , and they motivate a follow-up study using identical sensors to produce definitive room to room comparisons.
                 """)
        
        st.markdown("""
                    - The CO activity measured throughout all sensors is safe for humans,
                    staff, and equipment  despite the spikes in sensor 00:0f:00:70:91:0a. It only becomes concerning 
                    when levels start to approach 9–35 ppm and above depending on exposure duration.
                    
                    - A humidity level of 90% is extremely high and creates an uncomfortable
                    and damp working environment, encouraging the growth of mold and mildew that can
                    affect overall indoor conditions. For machines and circuit boards, such high humidity
                    poses a serious risk because moisture can condense on surfaces, leading to corrosion,
                    electrical faults, and faster material degradation. Maintaining humidity within the 40–60%
                    range is therefore crucial to protect both staff comfort and equipment reliability. So rooms where sensor 
                    00:0f:00:70:91:0a and 1c:bf:ce:15:ec:4d are stationed need dehumidfiers for better ventilation.
                    
                    - A temperature of 30 °C is above the ideal comfort range for staff and, while
                    still safe for machines and circuit boards, prolonged exposure can lead to discomfort
                    and faster wear. Improving ventilation, adding cooling systems, or using dedicated HVAC
                    can help maintain safer, more stable conditions.
                    """)
        st.subheader("Sensor motion and light summary:")
        st.markdown("""
                    - Sensor 1c:bf:ce:15:ec:4d dominates Motion detection and Light detection activity
                    - Sensor 00:0f:00:70:91:0a doesn't detect motion and also detects no light and even 
                    the light detected could just be signal noise 
                    - Sensor b8:27:eb:bf:9d:51 detects motion but doesn't detect light
                    """)
        
    # chart = resampled.groupby("Device")[["Humidity(%)", "carbon_monoxide(ppm(%))"]].corr()
    # st.table(chart)
    
    