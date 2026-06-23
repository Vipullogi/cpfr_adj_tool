# import streamlit as st
# import pandas as pd
# import math

# st.title("CPFR Casepack Adjustment Tool")
# file = st.file_uploader('Upload CPFR file', type=['csv'])

# if file is not None:
#     st.success(f"{file.name} is selected")

# if file is not None:
#     if st.button("Process file"):
#         cpfr_df = pd.read_csv(file)
#         st.success('File uploaded successfully')
        

# casepack_df = pd.read_excel("UOM -- North America OU (May 12, 2026).xlsx", usecols=["Item", "CasePackQTY"])

# def round_up_to_nearest(x, d):
#     if pd.isna(x) or pd.isna(d) or d == 0:
#         return x
#     return int(math.ceil(x / d) * d)

# try:
#     cpfr_df = pd.read_csv(file) # , encoding='latin1'

#     if 'Item' not in cpfr_df.columns or 'Fcst Type' not in cpfr_df.columns:
#         print(f"⚠️ Skipping {file.name}: Missing required columns.")

#     # Separate 'Order Fcst_Baseline' rows for adjustment
#     baseline_df = cpfr_df[cpfr_df['Fcst Type'] == 'Order Fcst_Baseline'].copy()
#     others_df = cpfr_df[cpfr_df['Fcst Type'] != 'Order Fcst_Baseline'].copy()

#     if not baseline_df.empty:
#         merged_df = baseline_df.merge(casepack_df, on='Item', how='left')
#         week_cols = [col for col in merged_df.columns if col.startswith('WK')]

#         for col in week_cols:
#             merged_df[col] = merged_df.apply(
#                 lambda row: round_up_to_nearest(row[col], row['CasePackQTY']), axis=1
#             )

#         merged_df.drop(columns=['CasePackQTY'], inplace=True)

#         # Combine adjusted + unadjusted rows and sort to preserve original order if needed
#         final_df = pd.concat([merged_df, others_df], ignore_index=True)
#     else:
#         final_df = cpfr_df.copy()

#     csv = final_df.to_csv(index=False)

#     st.download_button(
#         label='Download Adjusted file',
#         data= csv,
#         file_name =file.name,
#         mime='text/csv'
#     )

# except Exception as e:
#     print(f"❌ Error processing : {e}")

# print("✅ All files completed.")



import streamlit as st
import pandas as pd
import math

st.title("CPFR Casepack Adjustment Tool")

file = st.file_uploader(
    "Upload CPFR file",
    type=["csv"]
)

casepack_df = pd.read_excel(
    "UOM -- North America OU (May 12, 2026).xlsx",
    usecols=["Item", "CasePackQTY"]
)

def round_up_to_nearest(x, d):
    if pd.isna(x) or pd.isna(d) or d == 0:
        return x
    return int(math.ceil(x / d) * d)

if file is not None:

    st.success(f"{file.name} selected")

    if st.button("Process File"):

        try:

            cpfr_df = pd.read_csv(file)

            if 'Item' not in cpfr_df.columns or 'Fcst Type' not in cpfr_df.columns:
                st.error("Required columns Item and Fcst Type are missing.")

            else:

                baseline_df = cpfr_df[
                    cpfr_df['Fcst Type'] == 'Order Fcst_Baseline'].copy()

                others_df = cpfr_df[
                    cpfr_df['Fcst Type'] != 'Order Fcst_Baseline'].copy()

                if not baseline_df.empty:

                    merged_df = baseline_df.merge(
                        casepack_df,
                        on='Item',
                        how='left'
                    )

                    week_cols = [
                        col for col in merged_df.columns
                        if col.startswith('WK')
                    ]

                    for col in week_cols:

                        merged_df[col] = merged_df.apply(
                            lambda row:
                            round_up_to_nearest(
                                row[col],
                                row['CasePackQTY']
                            ),
                            axis=1
                        )

                    merged_df.drop(
                        columns=['CasePackQTY'],
                        inplace=True
                    )

                    final_df = pd.concat(
                        [merged_df, others_df],
                        ignore_index=True
                    )

                else:
                    final_df = cpfr_df.copy()

                csv = final_df.to_csv(index=False)

                st.success("Processing complete!")

                st.download_button(
                    label="Download Adjusted File",
                    data=csv,
                    file_name=file.name,
                    mime="text/csv"
                )

        except Exception as e:
            st.error(str(e))