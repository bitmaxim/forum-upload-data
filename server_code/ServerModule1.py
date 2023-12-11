import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server


@anvil.server.callable
def save_to_table(dicts, rows=None):
  if rows:
    dicts = list(dicts)[:rows]
  for d in dicts:
    # d is now a dict of {columnname -> value} for this row
    # We use Python's **kwargs syntax to pass the whole dict as
    # keyword arguments
    app_tables.my_table.add_row(**d)