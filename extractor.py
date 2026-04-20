import pandas as pd
from sqlalchemy import text
from db_connection import get_engine


def get_sample_data(limit=10):
    """
    Trae una muestra simple desde cdr_acd.
    """
    query = text("""
        SELECT
            recid,
            calldate,
            clid,
            src_o,
            src,
            dst,
            dcontext,
            channel,
            dstchannel,
            lastapp,
            lastdata,
            duration,
            billsec,
            disposition,
            amaflags,
            accountcode,
            uniqueid,
            userfield,
            id,
            blocked,
            linkedid,
            sequence,
            peeraccount,
            answer,
            end
        FROM asteriskcdrdb.cdr_acd
        ORDER BY calldate DESC
        LIMIT :limit
    """)

    engine = get_engine()

    with engine.connect() as connection:
        df = pd.read_sql(query, connection, params={"limit": limit})

    return df


def get_data_by_range(start_date, end_date):
    """
    Trae los registros dentro de un rango de fechas.
    """
    query = text("""
        SELECT
            recid,
            calldate,
            clid,
            src_o,
            src,
            dst,
            dcontext,
            channel,
            dstchannel,
            lastapp,
            lastdata,
            duration,
            billsec,
            disposition,
            amaflags,
            accountcode,
            uniqueid,
            userfield,
            id,
            blocked,
            linkedid,
            sequence,
            peeraccount,
            answer,
            end
        FROM asteriskcdrdb.cdr_acd
        WHERE calldate BETWEEN :start_date AND :end_date
        ORDER BY calldate ASC
    """)

    engine = get_engine()

    with engine.connect() as connection:
        df = pd.read_sql(
            query,
            connection,
            params={
                "start_date": start_date,
                "end_date": end_date
            }
        )

    return df