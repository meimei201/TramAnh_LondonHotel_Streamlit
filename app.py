#Import libraries
import streamlit as st
import openpyxl
import pandas as pd

#write title
st.title("Upload and preview data")

#Write description
st.write("Upload two hotels data files, merge on `Hotel ID`, and preview")

#Add files upload wiget for revenue and expense and location files

rev_exp_file = st.file_uploader("Upload revenue and expenses (xlsx)", type="xlsx")
loc_file = st.file_uploader("Upload location (xlsx)", type="xlsx")

#Check if both files have been uploaded 
if rev_exp_file and loc_file: #Nếu hai biến này k rỗng
    #Display a spinner while files are being processed
    with st.spinner("Reading and merging files..."):
        #Read in revenue and expense and location files
        df_rev_exp = pd.read_excel(rev_exp_file)
        df_loc = pd.read_excel(loc_file)
        #Merge files on 'Hotel ID'
        df = (
            df_rev_exp.merge(df_loc,on='Hotel ID',how='left')
        )

        #Display success message when files are merged
        st.success("Files merged successfully!")
        #Add subheader for merged data preview
        st.subheader("Merged data preview")
        #Display first 10 rows or merged data
        st.dataframe(df.head(10))

        #Cache computations that return data
        @st.cache_data #Gọi cache đã lưu của streamlit session

        #Create Dataframe to csv conversion fuction:
        def convert_df(df):
            return df.to_csv(index=False).encode('utf-8')
        #Convert merged dataframe to CSV for dowload:
        csv = convert_df(df)

        #Add dowload button to allow users to dowload merged data as csv file
        st.download_button(
            "Dowload full merged data as CSV",
             data=csv,
             file_name='merged_hotel_data.csv',
             mime='text/csv' #Định dạng xuất ra là CSV
        )
else:
    st.info("Please upload 2 files to proceed")
