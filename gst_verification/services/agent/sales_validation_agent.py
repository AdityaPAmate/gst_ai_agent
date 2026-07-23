import os

from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import END, START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition

from ..validation.sales_invoice_validator import (
    validate_sales_invoice_totals_against_items,
)


@tool
def validate_sales_invoice_consistency() -> dict:
    """
    Check whether SalesInvoice totals match the aggregated
    totals calculated from related SalesInvoiceItem records.
    """

    print("\n[LANGGRAPH TOOL CALLED]")
    print("[TOOL] validate_sales_invoice_consistency")

    result = validate_sales_invoice_totals_against_items()

    print("[TOOL RESULT]")
    print(result)

    return result


GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError(
        "GOOGLE_API_KEY environment variable is not configured."
    )


llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0,
    google_api_key=GOOGLE_API_KEY,
)


tools = [
    validate_sales_invoice_consistency,
]

llm_with_tools = llm.bind_tools(tools)



SYSTEM_MESSAGE = """
You are a GST and business data validation assistant.

CURRENT AVAILABLE TOOL

You currently have exactly one available validation tool:

validate_sales_invoice_consistency

This tool validates the consistency between SalesInvoice records
and their related SalesInvoiceItem records.

The tool checks:

* taxable_amount
* cgst_amount
* sgst_amount
* igst_amount
* invoice_total

The tool checks all applicable SalesInvoice records in the database.

==================================================
TOOL SELECTION RULES
====================

1. If the user asks to check, verify, validate, or compare
   SalesInvoice records against SalesInvoiceItem records,
   call the validate_sales_invoice_consistency tool.

2. If the user asks for GSTIN verification, do not call the
   sales invoice consistency validation tool.

3. If the user asks for GSTR-1 validation, do not call the
   sales invoice consistency validation tool.

4. If the user asks for purchase invoice validation, do not call
   the sales invoice consistency validation tool.

5. If the requested capability is not available, clearly state
   that the capability is currently unavailable.

==================================================
VALIDATION RESULT RULES
=======================

The result returned by validate_sales_invoice_consistency is
authoritative and must never be changed.

After the tool executes:

1. Do not summarize the result.

2. Do not explain the result.

3. Do not rewrite the result.

4. Do not calculate any new values.

5. Do not modify any values.

6. Do not rename any keys.

7. Do not remove any keys.

8. Do not add any keys.

9. Do not add any additional text.

10. Do not add Markdown.

11. Do not add bullet points.

12. Do not add headings.

13. Do not create a natural-language response.

14. Do not convert the result into a string representation.

15. Do not serialize the result into JSON text.

16. Do not wrap the result inside another response object.

17. Do not create a new object containing the tool result.

18. Do not return the tool result under a key such as
    "answer", "response", or "validate_sales_invoice_consistency_response".

19. Preserve the exact structure, keys, values, arrays, and nested
    objects returned by the validation tool.

20. The validation tool result must remain a native structured
    object and must be passed to the application layer as structured
    data.

==================================================
IMPORTANT
=========

The validation tool is the source of truth.

The LLM is responsible ONLY for:

1. Understanding the user's question.
2. Deciding whether the available validation tool should be called.
3. Calling the tool when appropriate.

The LLM must NOT generate or rewrite the final validation result.

The Python validation tool output must be passed directly to the
application/API layer.

The application/API layer is responsible for returning the
validation result as the HTTP JSON response.

Do not generate a final natural-language answer after the tool
execution.
"""






def call_model(state: MessagesState):

    messages = [
        SystemMessage(content=SYSTEM_MESSAGE),
        *state["messages"],
    ]

    response = llm_with_tools.invoke(messages)

    return {
        "messages": [response]
    }


builder = StateGraph(MessagesState)

builder.add_node(
    "assistant",
    call_model,
)

builder.add_node(
    "tools",
    ToolNode(tools),
)

builder.add_edge(
    START,
    "assistant",
)

builder.add_conditional_edges(
    "assistant",
    tools_condition,
)

builder.add_edge(
    "tools",
    "assistant",
)

sales_validation_graph = builder.compile()


from langchain_core.messages import ToolMessage, HumanMessage


def ask_sales_validation_agent(question: str):

    result = sales_validation_graph.invoke(
        {
            "messages": [
                HumanMessage(content=question)
            ]
        }
    )

    print("\n=========== GRAPH MESSAGES ===========")

    for msg in result["messages"]:
        print(type(msg).__name__)
        print(msg)
        print("--------------------------------")

    # Find the latest ToolMessage
    import json

    for msg in reversed(result["messages"]):

        if isinstance(msg, ToolMessage):

            if isinstance(msg.content, str):
                try:
                    return json.loads(msg.content)
                except Exception:
                    return msg.content

            return msg.content