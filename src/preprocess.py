import numpy as np
import pandas as pd
import os

"""
Airline Loyalty Program
Customer loyalty program data from Northern Lights Air (NLA), a fictitious airline based in Canada. In an effort to improve program enrollment, NLA ran a promotion between Feb - Apr 2018. Dataset includes loyalty program signups, enrollment and cancellation details, and additional customer information.

Analysis:
* What impact did the campaign have on loyalty program memberships (gross / net)?
* Was the campaign adoption more successful for certain demographics of loyalty members? 
* What impact did the campaign have on booked flights during the summer?

"""

"""
DATA extraction from dataset

"""
def load_raw_data() -> tuple[pd.DataFrame, pd.DataFrame]:
    customer_data_raw = pd.read_csv(
        os.path.join(os.path.dirname(__file__), "..", "data",'raw', "raw_customers.csv")
    )
    flight_data_raw = pd.read_csv(
        os.path.join(os.path.dirname(__file__), "..", "data",'raw', "raw_flights.csv")
    )

    return customer_data_raw,flight_data_raw

"""
Cleaning Data from Raw data 
"""
def clean_raw_data(customer_clean_data,flight_clean_data) -> tuple[pd.DataFrame, pd.DataFrame]:
    customer_clean_data.columns = customer_clean_data.columns.str.strip().str.lower().str.replace(' ', '_')
    print(customer_clean_data.head(),customer_clean_data.columns)
    customer_clean_data['salary'].fillna(0)
    customer_clean_data['enrollment_date'] = pd.to_datetime(
        customer_clean_data.enrollment_year.astype("str")
        + "-"
        + customer_clean_data.enrollment_month.astype("str")
        + "-01"
    )
    customer_clean_data['is_cancelled'] = np.where(
        customer_clean_data.cancellation_year.isna(),1,0
    )
    customer_clean_data['member_type'] = np.where(
        customer_clean_data.enrollment_type == "2018 Promotion","Promo","Standard"
    )
    promo_duration = {
        "start": "2018-02-01",
        "end": "2018-04-30"
    }
    customer_clean_data['is_in_promotion_window'] = np.where(
        (promo_duration['start'] <= customer_clean_data.enrollment_date)
        & (customer_clean_data.enrollment_date <= promo_duration['end']),
        1,0
    )
    customer_clean_data['is_summer_enrollment'] = np.where(
        (5 < customer_clean_data.enrollment_month) & (customer_clean_data.enrollment_month < 9),
        1,0
    )

    flight_clean_data.columns = flight_clean_data.columns.str.strip().str.lower().str.replace(' ', '_')
    flight_clean_data['date'] = pd.to_datetime(
        flight_clean_data.year.astype("str")
        + "-"
        + flight_clean_data.month.astype("str")
        + "-01"
    )
    flight_clean_data['is_in_summer'] = np.where(
        (flight_clean_data.year == 2018) & (flight_clean_data.month.isin([6,7,8])),
        1,0
    )


    return customer_clean_data,flight_clean_data


def main() -> None:
    raw_customer, raw_flight = load_raw_data()
    customers, flights = clean_raw_data(raw_customer, raw_flight)
    print("Total customers:", len(customers))
    print("Unique loyalty numbers:", customers["loyalty_number"].nunique())
    print("Total flight rows:", len(flights))
    print("Missing values in customers:\n", customers.isna().sum())
    print("Missing values in flights:\n", flights.isna().sum())

    # Save clean files for Tableau
    customers.to_csv(
        os.path.join(os.path.dirname(__file__), "..", "data", 'processed', "clean_customers.csv"),
        index=False
    )
    flights.to_csv(
        os.path.join(os.path.dirname(__file__), "..", "data", 'processed', "clean_flights.csv"),
        index=False
    )
    print("Done! Clean files saved.")

    return


if __name__ == "__main__":
  main()