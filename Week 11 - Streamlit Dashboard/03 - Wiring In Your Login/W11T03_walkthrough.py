{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "22953d06",
   "metadata": {},
   "source": [
    "# Week 11 · Topic 3 — Wiring In Your Login\n",
    "\n",
    "**Box we are building: OUTPUT, but only for the right person**\n",
    "\n",
    "Week 9's `register_user`/`login_user`, as a real web form — and a page that\n",
    "will not show its contents to anyone who has not logged in.\n",
    "\n",
    "> **Already know this?** Skip to the *Topic 3 Challenge*."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "af19cbba",
   "metadata": {},
   "source": [
    "> These cells show Streamlit code for reading, the way every walkthrough\n",
    "\n",
    "\n",
    "> has — but Streamlit pages only really come alive with `streamlit run`.\n",
    "\n",
    "\n",
    "> Try each idea by running the matching `examples/` file that way, not by\n",
    "\n",
    "\n",
    "> executing these cells directly."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "fdac0251",
   "metadata": {},
   "source": [
    "---\n",
    "## 1. `st.form()` — batch inputs, nothing reruns until submit\n",
    "\n",
    "Without a form, every keystroke reruns the whole script. Inside a form,\n",
    "nothing happens until the submit button is pressed."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 17,
   "id": "56e5c90d",
   "metadata": {},
   "outputs": [
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "2026-12-16 17:52:38.416 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.417 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.418 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.418 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.419 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.420 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.421 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.421 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.422 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.422 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.423 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.423 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.423 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.423 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.424 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.424 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.425 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.425 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.425 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n"
     ]
    }
   ],
   "source": [
    "with st.form(\"register_form\"):\n",
    "    username = st.text_input(\"Username\")\n",
    "    password = st.text_input(\"Password\", type=\"password\")\n",
    "    submitted = st.form_submit_button(\"Register\")\n",
    "\n",
    "if submitted:\n",
    "    st.success(f\"Registered {username}.\")"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "39f74981",
   "metadata": {},
   "source": [
    "### Your turn\n",
    "Build a form with two inputs and a submit button, and show a success message using the values once submitted."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 18,
   "id": "a3d7fa08",
   "metadata": {},
   "outputs": [
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "2026-12-16 17:52:38.431 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.432 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.432 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.432 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.433 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.433 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.434 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.434 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.434 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.434 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.434 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.434 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.435 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.435 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.435 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.435 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.435 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.435 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.436 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n"
     ]
    }
   ],
   "source": [
    "# your code here\n",
    "import streamlit as st\n",
    "\n",
    "with st.form(\"two_input_form\"):\n",
    "    name = st.text_input(\"Your name\")\n",
    "    role = st.text_input(\"Your role\")\n",
    "    submitted = st.form_submit_button(\"Submit\")\n",
    "\n",
    "if submitted:\n",
    "    st.success(f\"Submitted: {name} ({role})\")"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "85081d17",
   "metadata": {},
   "source": [
    "---\n",
    "## 2. Wiring in real bcrypt — Week 9, inside a form now"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 19,
   "id": "6128d76e",
   "metadata": {},
   "outputs": [],
   "source": [
    "import bcrypt\n",
    "\n",
    "def login(username, password, users):\n",
    "    hashed = users.get(username)\n",
    "    if hashed is None:\n",
    "        return False\n",
    "    return bcrypt.checkpw(password.encode(), hashed)\n",
    "\n",
    "# same function as Week 9 - only what CALLS it has changed"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "594552cc",
   "metadata": {},
   "source": [
    "### Your turn\n",
    "In `examples/01_forms_and_session_state.py`, register a user through the form, then log in as them."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 20,
   "id": "2cb06877",
   "metadata": {},
   "outputs": [
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "2026-12-16 17:52:38.446 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.446 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.447 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.447 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.448 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.448 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.448 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.448 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.448 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.449 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.449 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.449 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.449 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.449 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.449 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.449 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.450 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.450 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.450 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.450 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.459 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.459 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.460 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.460 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.460 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.460 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.460 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.460 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.460 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.460 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.461 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.461 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.461 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.461 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.461 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.461 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.462 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.462 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:52:38.462 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n"
     ]
    }
   ],
   "source": [
    "# your code here\n",
    "import bcrypt\n",
    "import streamlit as st\n",
    "\n",
    "if \"users\" not in st.session_state:\n",
    "    st.session_state.users = {}\n",
    "\n",
    "with st.form(\"register_form\"):\n",
    "    reg_user = st.text_input(\"New username\")\n",
    "    reg_pass = st.text_input(\"New password\", type=\"password\")\n",
    "    reg_submitted = st.form_submit_button(\"Register\")\n",
    "\n",
    "if reg_submitted:\n",
    "    if not reg_user or not reg_pass:\n",
    "        st.error(\"Enter both a username and password.\")\n",
    "    elif reg_user in st.session_state.users:\n",
    "        st.error(\"Username already exists.\")\n",
    "    else:\n",
    "        st.session_state.users[reg_user] = bcrypt.hashpw(reg_pass.encode(\"utf-8\"), bcrypt.gensalt())\n",
    "        st.success(f\"Registered {reg_user}.\")\n",
    "\n",
    "with st.form(\"login_form\"):\n",
    "    login_user = st.text_input(\"Username\")\n",
    "    login_pass = st.text_input(\"Password\", type=\"password\")\n",
    "    login_submitted = st.form_submit_button(\"Log in\")\n",
    "\n",
    "if login_submitted:\n",
    "    stored_hash = st.session_state.users.get(login_user)\n",
    "    if stored_hash and bcrypt.checkpw(login_pass.encode(\"utf-8\"), stored_hash):\n",
    "        st.success(f\"Welcome back, {login_user}!\")\n",
    "    else:\n",
    "        st.error(\"Invalid username or password.\")"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "6de7d4ff",
   "metadata": {},
   "source": [
    "---\n",
    "## 3. Storing the login result in `session_state`\n",
    "\n",
    "The same pattern as Topic 1's counter — `logged_in` needs to survive every\n",
    "rerun after the click, not just the one that set it."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 21,
   "id": "96154132",
   "metadata": {},
   "outputs": [
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "2026-12-16 17:52:38.467 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n"
     ]
    }
   ],
   "source": [
    "if \"logged_in\" not in st.session_state:\n",
    "    st.session_state.logged_in = False\n",
    "\n",
    "if login_submitted and login(username, password, users):\n",
    "    st.session_state.logged_in = True\n",
    "    st.rerun()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "be6eefac",
   "metadata": {},
   "source": [
    "### Your turn\n",
    "Explain, in one sentence, why `st.rerun()` is called immediately after setting `logged_in = True`."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 26,
   "id": "47c61f30",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "'Calling st.rerun() forces an immediate\\nfull rerun of the script so the UI updates\\nright away to reflect st.session_state.logged_in = True \\nwithout waiting for another user action.'"
      ]
     },
     "execution_count": 26,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "# your code here\n",
    "\"\"\"Calling st.rerun() forces an immediate\n",
    "full rerun of the script so the UI updates\n",
    "right away to reflect st.session_state.logged_in = True \n",
    "without waiting for another user action.\"\"\""
   ]
  },
  {
   "cell_type": "markdown",
   "id": "46d5407b",
   "metadata": {},
   "source": [
    "---\n",
    "## 4. Protecting a page — `st.stop()`\n",
    "\n",
    "Everything after `st.stop()` never runs, for a logged-out user."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 27,
   "id": "442ea054",
   "metadata": {},
   "outputs": [
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "2026-12-16 17:55:08.432 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.435 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.436 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.438 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.438 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.440 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.441 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.441 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n"
     ]
    },
    {
     "data": {
      "text/plain": [
       "DeltaGenerator(_form_data=FormData(form_id='challenge_login'))"
      ]
     },
     "execution_count": 27,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "def require_login():\n",
    "    if not st.session_state.logged_in:\n",
    "        st.warning(\"Please log in to see this page.\")\n",
    "        st.stop()\n",
    "\n",
    "require_login()\n",
    "st.title(\"Protected Dashboard\")"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "548549af",
   "metadata": {},
   "source": [
    "### Your turn\n",
    "In `examples/02_protecting_a_page.py`, confirm the dashboard is hidden when logged out and appears once logged in."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 28,
   "id": "2c2e9265",
   "metadata": {},
   "outputs": [],
   "source": [
    "# your code here\n",
    "import streamlit as st\n",
    "\n",
    "\n",
    "def require_login():\n",
    "    if not st.session_state.get(\"logged_in\", False):\n",
    "        st.warning(\"Please log in first: go to the Home page and log in.\")\n",
    "        st.stop()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "57b674d2",
   "metadata": {},
   "source": [
    "---\n",
    "## 5. One guard function for every page\n",
    "\n",
    "A protected page starts by checking `st.session_state`. If every page repeats those lines, one change means editing every page. Instead, write the check\n",
    "once in its own file and call it first on each page:\n",
    "\n",
    "```python\n",
    "# app_model/session.py (in your project)\n",
    "import streamlit as st\n",
    "\n",
    "def require_login():\n",
    "    if not st.session_state.get(\"logged_in\", False):\n",
    "        st.warning(\"Please log in first: go to the Home page and log in.\")\n",
    "        st.stop()\n",
    "```\n",
    "\n",
    "```python\n",
    "# at the top of every protected page\n",
    "from app_model.session import require_login\n",
    "\n",
    "require_login()\n",
    "st.title(\"Data\")          # only reached if the user is logged in\n",
    "```\n",
    "\n",
    "`st.session_state.get(\"logged_in\", False)` is used rather than `st.session_state[\"logged_in\"]` because on a visitor's first page load the\n",
    "key does not exist yet, and the square-bracket form would raise `KeyError`. `st.stop()` ends the page there, so nothing below it is shown.\n",
    "\n",
    "## 6. Messages from your own functions\n",
    "\n",
    "In Weeks 9 and 10 your `register_user()` and `login_user()` return `(ok, message)`. A Streamlit page only has to show it:\n",
    "\n",
    "```python\n",
    "ok, message = login_user(conn, username, password)\n",
    "if ok:\n",
    "    st.session_state[\"logged_in\"] = True\n",
    "    st.session_state[\"username\"] = username\n",
    "    st.rerun()\n",
    "else:\n",
    "    st.error(message)\n",
    "```\n",
    "\n",
    "`st.rerun()` runs the page again straight away, so the user sees the logged-in view without pressing anything else. The page contains no password\n",
    "checking at all; that stays in `app_model/users.py`."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "394f553b",
   "metadata": {},
   "source": [
    "### Your turn\n",
    "Write `require_login()` in its own file as shown, then call `require_login()` at the top of `examples/02_protecting_a_page.py` in place of its own check."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "8b0f62b0",
   "metadata": {},
   "source": [
    "---\n",
    "## Topic 3 Challenge\n",
    "\n",
    "Combine a register form and a login form on one page. After a successful\n",
    "login, hide both forms and show a protected message using `st.stop()`."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 29,
   "id": "a707cd16",
   "metadata": {},
   "outputs": [
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "2026-12-16 17:55:08.563 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.574 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.575 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.575 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.576 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.576 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.576 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.577 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.577 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.578 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.578 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.578 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.578 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.578 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.579 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.579 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.579 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.579 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.579 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.579 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.580 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.580 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.580 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.580 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.580 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.580 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.580 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.581 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.581 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.581 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.581 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.581 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.581 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.581 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.582 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.582 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.582 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.582 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.582 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.582 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.582 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-16 17:55:08.582 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n"
     ]
    }
   ],
   "source": [
    "# your code here\n",
    "import bcrypt\n",
    "import streamlit as st\n",
    "\n",
    "if \"users\" not in st.session_state:\n",
    "    st.session_state.users = {}\n",
    "if \"logged_in\" not in st.session_state:\n",
    "    st.session_state.logged_in = False\n",
    "if \"current_user\" not in st.session_state:\n",
    "    st.session_state.current_user = \"\"\n",
    "\n",
    "if st.session_state.logged_in:\n",
    "    st.success(f\"Protected area — logged in as {st.session_state.current_user}.\")\n",
    "    if st.button(\"Log out\"):\n",
    "        st.session_state.logged_in = False\n",
    "        st.session_state.current_user = \"\"\n",
    "        st.rerun()\n",
    "    st.stop()\n",
    "\n",
    "with st.form(\"challenge_register\"):\n",
    "    r_user = st.text_input(\"Register username\")\n",
    "    r_pass = st.text_input(\"Register password\", type=\"password\")\n",
    "    if st.form_submit_button(\"Register\"):\n",
    "        if r_user and r_pass and r_user not in st.session_state.users:\n",
    "            st.session_state.users[r_user] = bcrypt.hashpw(r_pass.encode(\"utf-8\"), bcrypt.gensalt())\n",
    "            st.success(\"Registered! Now log in below.\")\n",
    "        else:\n",
    "            st.error(\"Could not register user.\")\n",
    "\n",
    "with st.form(\"challenge_login\"):\n",
    "    l_user = st.text_input(\"Login username\")\n",
    "    l_pass = st.text_input(\"Login password\", type=\"password\")\n",
    "    if st.form_submit_button(\"Log in\"):\n",
    "        pw_hash = st.session_state.users.get(l_user)\n",
    "        if pw_hash and bcrypt.checkpw(l_pass.encode(\"utf-8\"), pw_hash):\n",
    "            st.session_state.logged_in = True\n",
    "            st.session_state.current_user = l_user\n",
    "            st.rerun()\n",
    "        else:\n",
    "            st.error(\"Wrong username or password.\")"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "62139790",
   "metadata": {},
   "source": [
    "---\n",
    "## Same idea, three fields\n",
    "\n",
    "| Field | Looks like |\n",
    "|---|---|\n",
    "| **AI / Data Science** | gating a shared dataset behind sign-in |\n",
    "| **Cyber Security** | the exact login your incident console's own users go through |\n",
    "| **IT** | restricting a monitoring dashboard to authorised staff |"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "372c7782",
   "metadata": {},
   "source": [
    "---\n",
    "## Common mistakes\n",
    "\n",
    "| Mistake | What you see | Fix |\n",
    "|---|---|---|\n",
    "| a widget outside `st.form()` causing reruns on every keystroke | laggy, jumpy typing | move related inputs inside one `st.form()` |\n",
    "| forgetting `st.rerun()` after setting `logged_in = True` | the page does not update until the next unrelated interaction | call `st.rerun()` right after the state change |\n",
    "| checking login state after already showing protected content | a flash of content before the gate | check and `st.stop()` at the very top of the page |\n",
    "| `StreamlitAPIException: form_submit_button() must be used inside a form` | exactly what it says | make sure the button is indented inside the `with st.form(...)` block |\n",
    "| `st.session_state[\"logged_in\"]` on a first visit | `KeyError` | use `st.session_state.get(\"logged_in\", False)` |\n",
    "\n",
    "## Go deeper\n",
    "\n",
    "`examples/01_forms_and_session_state.py` — the full register/login flow, as a form\n",
    "`examples/02_protecting_a_page.py` — st.stop(), gating content on session_state"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "9260cfb8",
   "metadata": {},
   "source": [
    "---\n",
    "## Recap\n",
    "\n",
    "| You can now | Using |\n",
    "|---|---|\n",
    "| batch form inputs | `st.form()` / `st.form_submit_button()` |\n",
    "| wire in real auth | Week 9's functions, called from the form |\n",
    "| remember login state | `st.session_state.logged_in` |\n",
    "| hide content until logged in | `st.stop()` |\n",
    "| protect many pages with one function | `require_login()` that calls `st.stop()` |\n",
    "| show a function's result in the page | `ok, message = ...`, then `st.success(message)` or `st.error(message)` |\n",
    "\n",
    "**Next:** Topic 4 — organising the page, and shipping it."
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
   "version": "3.14.8"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
