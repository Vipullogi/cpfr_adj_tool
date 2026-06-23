import streamlit as st
import pandas as pd
import math
from pathlib import Path


BASE_DIR = Path(__file__).parent

casepack_file = BASE_DIR / "UOM -- North America OU (May 12, 2026).xlsx"

casepack_df = pd.read_excel(
    casepack_file,
    usecols=["Item", "CasePackQTY"]
)


st.title("CPFR Casepack Adjustment Tool")

file = st.file_uploader(
    "Upload CPFR file",
    type=["csv"]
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