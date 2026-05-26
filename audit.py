import pandas as pd
import os
from datetime import datetime


def log_action(
    role,
    client,
    risk,
    action
):

    log_data = {
        "Timestamp": [datetime.now()],
        "UserRole": [role],
        "Client": [client],
        "RiskProfile": [risk],
        "Action": [action]
    }

    log_df = pd.DataFrame(log_data)

    file_path = "audit_log.csv"

    if os.path.exists(file_path):

        existing_df = pd.read_csv(file_path)

        updated_df = pd.concat(
            [existing_df, log_df],
            ignore_index=True
        )

        updated_df.to_csv(
            file_path,
            index=False
        )

    else:

        log_df.to_csv(
            file_path,
            index=False
        )