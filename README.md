# AI DAX Generator

A small Streamlit app that writes Power BI DAX from a plain-English request. It sends Google Gemini a description of the data model with every request, so the answer is written for this model's own tables, columns and business rules.

**Tools:** Python, Streamlit, Google Gemini API, Power BI (DAX)

**Live app:** [dax-generator.streamlit.app](https://dax-generator.streamlit.app) (bring your own Gemini API key)

![The app after generating a Return Rate % measure](images/app_screenshot.png)

## Why I built it

General AI tools often invent table or column names when asked for DAX, because they can't see the model. This app keeps the model in one text file, [`powerbi_schema.txt`](powerbi_schema.txt), and includes it in every prompt. The file covers:

- tables, columns and relationships
- data types, for example that a discount of 10% is stored as `10`
- business rules, for example that gross profit leaves out shipping

## How it works

1. Choose a measure, calculated column or calculated table.
2. Describe what it should calculate, with an optional test case.
3. The app combines the request, the schema and a set of DAX rules into one prompt for Gemini.
4. It shows the DAX to copy or download, with an explanation, any assumptions and how to check it.

## Example

**Request:** Percentage of orders that were returned. Count each returned order once, even if it has more than one return record.

**Generated DAX:**

```dax
Return Rate % =
VAR TotalOrders =
    DISTINCTCOUNT ( Orders[OrderID] )
VAR ReturnedOrders =
    DISTINCTCOUNT ( Returns[Order_ID] )
VAR Calculation =
    DIVIDE ( ReturnedOrders, TotalOrders )
RETURN
    COALESCE ( Calculation, 0 )
```

I reviewed the logic by hand. It uses only columns from the schema, and `DISTINCTCOUNT` makes sure an order with several return records is counted once.

## What's in this repository

| File | Contents |
|---|---|
| [`app.py`](app.py) | The Streamlit screen and the prompt |
| [`gemini_service.py`](gemini_service.py) | The connection to the Gemini API |
| [`powerbi_schema.txt`](powerbi_schema.txt) | The data model: an example e-commerce sales model |
| [`list_models.py`](list_models.py) | Lists the Gemini models your key can use |
| [`.env.example`](.env.example) | Template for your own settings |

## Run it yourself

You need Python 3.10 or later and a Gemini API key from [Google AI Studio](https://aistudio.google.com/).

```bash
pip install -r requirements.txt
```

```bash
streamlit run app.py
```

The app needs **your own Gemini key**, because no key is included in this repository. Give it one in either way:

- paste it into the box in the sidebar, where it is used for that session only, or
- copy `.env.example` to a new file called `.env` and add it there. Git ignores `.env`, so it is never uploaded.

To use your own model, replace the contents of `powerbi_schema.txt`.

## Limits

- The app asks Gemini to use only the schema, but it **does not check the result**. Test every measure in Power BI before using it.
- The schema is typed by hand, so it must be updated when the model changes.

## Next steps

- Flag any table or column in the output that isn't in the schema.
- Generate a set of measures with known answers and publish how many are correct.

---

Made by Priyanshu
