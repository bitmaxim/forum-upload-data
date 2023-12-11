from ._anvil_designer import Form1Template
from anvil import *
import anvil.server


class Form1(Form1Template):

  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

  def csv_file_loader_change(self, file, **event_args):
    """This method is called when a new file is loaded into this FileLoader"""
    if file:
      anvil.server.call('upload_csv_data', file, self.rows_text_box.text)
      self.csv_file_loader.text = "CSV file uploaded"

  def excel_file_loader_change(self, file, **event_args):
    """This method is called when a new file is loaded into this FileLoader"""
    if file:
      anvil.server.call('upload_excel_data', file, self.rows_text_box.text)
      self.excel_file_loader.text = "Excel file uploaded"

