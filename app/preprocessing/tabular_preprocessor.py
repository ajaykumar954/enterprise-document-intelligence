def dataframe_to_text(df):

    records = []

    for _, row in df.iterrows():

        values = []

        for column, value in row.items():

            values.append(
                f"{column}: {value}"
            )

        records.append(
            "\n".join(values)
        )

    return "\n\n".join(records)