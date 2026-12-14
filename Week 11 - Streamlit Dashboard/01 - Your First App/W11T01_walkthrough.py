{
 "cells": [
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# Week 11 · Topic 1 — Your First App\n",
    "\n",
    "**Box we are building: OUTPUT, for someone else**\n",
    "\n",
    "Everything before now ran in a terminal, for you. This week: a page, in a\n",
    "browser, for anyone.\n",
    "\n",
    "> **Already know this?** Skip to the *Topic 1 Challenge*, then help a neighbour."
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "> These cells show Streamlit code for reading, the way every walkthrough\n",
    "> has — but Streamlit pages only really come alive with `streamlit run`.\n",
    "> Try each idea by running the matching `examples/` file that way, not by\n",
    "> executing these cells directly."
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "---\n",
    "## 1. `st.title`, `st.write` — the basics\n",
    "\n",
    "Run with `streamlit run`, not `python` — a plain Python run will not show\n",
    "you a page."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 8,
   "metadata": {},
   "outputs": [
    {
     "ename": "ModuleNotFoundError",
     "evalue": "No module named 'streamlit'",
     "output_type": "error",
     "traceback": [
      "\u001b[0;31m---------------------------------------------------------------------------\u001b[0m",
      "\u001b[0;31mModuleNotFoundError\u001b[0m                       Traceback (most recent call last)",
      "Cell \u001b[0;32mIn[8], line 1\u001b[0m\n\u001b[0;32m----> 1\u001b[0m \u001b[38;5;28;01mimport\u001b[39;00m\u001b[38;5;250m \u001b[39m\u001b[38;5;21;01mstreamlit\u001b[39;00m\u001b[38;5;250m \u001b[39m\u001b[38;5;28;01mas\u001b[39;00m\u001b[38;5;250m \u001b[39m\u001b[38;5;21;01mst\u001b[39;00m\n\u001b[1;32m      3\u001b[0m st\u001b[38;5;241m.\u001b[39mtitle(\u001b[38;5;124m\"\u001b[39m\u001b[38;5;124mOps Console\u001b[39m\u001b[38;5;124m\"\u001b[39m)\n\u001b[1;32m      4\u001b[0m st\u001b[38;5;241m.\u001b[39mwrite(\u001b[38;5;124m\"\u001b[39m\u001b[38;5;124mThis app monitors real repository data.\u001b[39m\u001b[38;5;124m\"\u001b[39m)\n",
      "\u001b[0;31mModuleNotFoundError\u001b[0m: No module named 'streamlit'"
     ]
    }
   ],
   "source": [
    "import streamlit as st\n",
    "\n",
    "st.title(\"Ops Console\")\n",
    "st.write(\"This app monitors real repository data.\")"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### Your turn\n",
    "In `examples/01_your_first_app.py`, add your own title and two `st.write()` calls, then run it with `streamlit run`."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 9,
   "metadata": {},
   "outputs": [
    {
     "ename": "ModuleNotFoundError",
     "evalue": "No module named 'streamlit'",
     "output_type": "error",
     "traceback": [
      "\u001b[0;31m---------------------------------------------------------------------------\u001b[0m",
      "\u001b[0;31mModuleNotFoundError\u001b[0m                       Traceback (most recent call last)",
      "Cell \u001b[0;32mIn[9], line 1\u001b[0m\n\u001b[0;32m----> 1\u001b[0m \u001b[38;5;28;01mimport\u001b[39;00m\u001b[38;5;250m \u001b[39m\u001b[38;5;21;01mstreamlit\u001b[39;00m\u001b[38;5;250m \u001b[39m\u001b[38;5;28;01mas\u001b[39;00m\u001b[38;5;250m \u001b[39m\u001b[38;5;21;01mst\u001b[39;00m\n\u001b[1;32m      3\u001b[0m st\u001b[38;5;241m.\u001b[39mtitle(\u001b[38;5;124m\"\u001b[39m\u001b[38;5;124mRepository & Telemetry Monitor\u001b[39m\u001b[38;5;124m\"\u001b[39m)\n\u001b[1;32m      4\u001b[0m st\u001b[38;5;241m.\u001b[39mwrite(\u001b[38;5;124m\"\u001b[39m\u001b[38;5;124mTracking live build status and system metrics.\u001b[39m\u001b[38;5;124m\"\u001b[39m)\n",
      "\u001b[0;31mModuleNotFoundError\u001b[0m: No module named 'streamlit'"
     ]
    }
   ],
   "source": [
    "import streamlit as st\n",
    "\n",
    "st.title(\"Repository & Telemetry Monitor\")\n",
    "st.write(\"Tracking live build status and system metrics.\")\n",
    "st.write(\"Updated automatically on every page interaction.\")"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "---\n",
    "## 2. Every `st.` call draws one element, top to bottom\n",
    "\n",
    "Your script runs like a normal file — each line that calls Streamlit adds\n",
    "one more thing to the page, in order."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "st.write(\"This line...\")\n",
    "st.write(\"...comes after the one above, exactly like the code.\")"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### Your turn\n",
    "Predict, then check: what order do three `st.write()` calls appear in on the page?"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "16ac672f",
   "metadata": {},
   "outputs": [],
   "source": [
    "# your code here\n",
    "st.write(\"First line\")\n",
    "st.write(\"Second line\")\n",
    "st.write(\"Third line\")"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "8a5048c3",
   "metadata": {},
   "source": [
    "---\n",
    "## 3. The rerun model — the one idea the rest of the week depends on\n",
    "\n",
    "Every interaction — a click, a typed character, a slider drag — reruns your\n",
    "**entire script**, from the top."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "9376ffb2",
   "metadata": {},
   "outputs": [],
   "source": [
    "name = st.text_input(\"Your name\")\n",
    "if st.button(\"Scan now\"):\n",
    "    st.write(\"Scanning...\")"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "b47039ba",
   "metadata": {},
   "source": [
    "```\n",
    "you click a button\n",
    "        │\n",
    "        ▼\n",
    "the WHOLE script runs again, top to bottom\n",
    "        │\n",
    "        ▼\n",
    "Streamlit redraws the page with the new values\n",
    "```"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "149d2081",
   "metadata": {},
   "source": [
    "### Your turn\n",
    "Add a `st.slider()` and a `st.write()` showing its value — move it and watch the whole page redraw."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "5ba537ea",
   "metadata": {},
   "outputs": [],
   "source": [
    "# your code here\n",
    "level = st.slider(\"Select threshold\", 0, 100, 50)\n",
    "st.write(\"Current threshold:\", level)"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "8685b6f9",
   "metadata": {},
   "source": [
    "---\n",
    "## 4. The catch: plain variables reset on every rerun\n",
    "\n",
    "`st.session_state` is the one thing that survives a rerun — everything else\n",
    "starts fresh, every time."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "bdf0b458",
   "metadata": {},
   "outputs": [],
   "source": [
    "if \"count\" not in st.session_state:\n",
    "    st.session_state.count = 0\n",
    "\n",
    "if st.button(\"Add one\"):\n",
    "    st.session_state.count += 1\n",
    "\n",
    "st.write(\"Total:\", st.session_state.count)"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "b5f2081d",
   "metadata": {},
   "source": [
    "### Your turn\n",
    "In `examples/02_widgets_and_reruns.py`, add a second counter that decreases, using its own `session_state` key."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "8b44bb29",
   "metadata": {},
   "outputs": [],
   "source": [
    "# your code here\n",
    "if \"down_count\" not in st.session_state:\n",
    "    st.session_state.down_count = 10\n",
    "\n",
    "if st.button(\"Subtract one\"):\n",
    "    st.session_state.down_count -= 1\n",
    "\n",
    "st.write(\"Down Total:\", st.session_state.down_count)"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "7d01ff60",
   "metadata": {},
   "source": [
    "---\n",
    "## Topic 1 Challenge\n",
    "\n",
    "Build a page with a text input, a button, and a `session_state` counter that\n",
    "increases every time the button is clicked — the input's current value\n",
    "should still show correctly after each click."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "f8a8c5d6",
   "metadata": {},
   "outputs": [],
   "source": [
    "if \"clicks\" not in st.session_state:\n",
    "    st.session_state.clicks = 0\n",
    "\n",
    "user_text = st.text_input(\"Enter a message\")\n",
    "\n",
    "if st.button(\"Submit\"):\n",
    "    st.session_state.clicks += 1\n",
    "\n",
    "st.write(\"Current input:\", user_text)\n",
    "st.write(\"Button clicks:\", st.session_state.clicks)"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "---\n",
    "## Same idea, three fields\n",
    "\n",
    "| Field | Looks like |\n",
    "|---|---|\n",
    "| **AI / Data Science** | a dashboard someone can open without running any Python themselves |\n",
    "| **Cyber Security** | an incident console a non-technical colleague can actually use |\n",
    "| **IT** | a status page anyone on the team can check, not just you |"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "---\n",
    "## Common mistakes\n",
    "\n",
    "| Mistake | What you see | Fix |\n",
    "|---|---|---|\n",
    "| running with `python file.py` | nothing happens, or a bare warning — no page | use `streamlit run file.py` |\n",
    "| expecting a plain variable to remember a value across clicks | it resets to its initial value every rerun | use `st.session_state` instead |\n",
    "| assuming only the clicked widget's code re-runs | the WHOLE script runs again, every time | design around full reruns, not partial updates |\n",
    "| being surprised errors appear in the browser | looking at the terminal and seeing nothing new | Streamlit renders exceptions on the page itself |\n",
    "\n",
    "## Go deeper\n",
    "\n",
    "`examples/01_your_first_app.py` — title, write, markdown, the basics\n",
    "`examples/02_widgets_and_reruns.py` — widgets, the rerun model, session_state\n",
    "Docs: [Streamlit documentation](https://docs.streamlit.io/)"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "---\n",
    "## Recap\n",
    "\n",
    "| You can now | Using |\n",
    "|---|---|\n",
    "| show text and data | `st.title()`, `st.write()` |\n",
    "| run the page | `streamlit run file.py` |\n",
    "| explain the rerun model | the whole script runs again, every interaction |\n",
    "| remember something across reruns | `st.session_state` |\n",
    "\n",
    "**Next:** Topic 2 — showing real data, and letting someone filter it."
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.9.6"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
