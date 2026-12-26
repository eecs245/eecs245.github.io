---
layout: default
title: "⚙️ Environment Setup"
nav_order: 4
description: Run EECS 245 notebooks in Google Colab or with Jupyter on your computer.
---

# {{ page.title }}

Environment setup coming soon!

{% comment %}

# {{ page.title }}
{:.no_toc}

In EECS 245, we’ll use Python in [Jupyter Notebooks](https://jupyter.org/) to explore machine learning. A notebook combines code, explanations, and plots in one document. You can work in your browser or on your own computer.

<link rel="stylesheet" href="{{ '/assets/setup-tabs.css' | relative_url }}">
<div class="setup-tabs" aria-label="Choose a notebook environment">
  <a href="#colab" id="tab-colab">Google Colab</a>
  <a href="#local" id="tab-local">Local setup</a>
</div>

<section id="colab" markdown="1">

[Google Colab](https://colab.research.google.com/) runs notebooks in your browser. There’s nothing to install. Sign in with your **`@umich.edu` account**.

## Opening a Notebook

For assignments with a **🪄 magic link 🪄**, click the link on the [course homepage](../) or in the assignment writeup. It opens a template in Colab. Let’s use `lab01.ipynb` as an example.

1. Check the account in the top-right corner. If you’re signed in with a personal Google account, switch to your `@umich.edu` account.
2. Click **Copy to Drive** to create your own editable copy.
3. Rename `Copy of lab01.ipynb` to `yourlastname-lab01.ipynb`, e.g. `rampure-lab01.ipynb`. Save your changes.

{: .blue }
**Coming back to an assignment?** Open your renamed copy in the `Colab Notebooks` folder in [Google Drive](https://drive.google.com/). Clicking the magic link again opens the original template.

Use **File → Locate in Drive** to find the copy you’re working on. You can star the folder using **Organize → Add to starred**. Save your notebook frequently!

---

## Running Code in a Notebook

A **cell** is the basic building block of a Jupyter Notebook. Cells can contain either code or writing (called Markdown, which is a language for formatting text). Run a code cell by pressing `Shift` + `Enter`, or by pressing the play button next to a cell.

The first few cells may download assignment files, import Python packages, or perform additional setup. Run these cells in order from the top of the notebook and wait for each to finish.

The notebook remembers the results of cells you have already run during the current session, so the order in which you run cells matters! If you close the notebook or reconnect after being idle, follow these steps.
1. Click the triangle dropdown next to `Run all`, and click `Restart session`.
1. Manually re-run all of the cells in the notebook, starting with the first code cell and stopping at the point you are currently working on.

</section>

<section id="local" markdown="1">

Set up Jupyter on your computer once, then use Git to get new assignments. You’ll need a terminal and the course [environment file](../resources/environment.yml){:download="environment.yml"}.

[Installation](#step-0-if-using-windows-install-wsl) • [Getting assignments](#course-git) • [Quick reference](#local-summary) • [Troubleshooting](#local-faqs)

## Local Setup

[This video](https://www.loom.com/share/b74ed3c77fe74ef4a4fa4fcc2b247699) walks through most of the steps here, but it’s not a substitute for reading this page carefully. (The video was originally recorded for a different class, which is why some of the names are different than what we're using here.)

<div style="position: relative; padding-bottom: 56.25%; height: 0;"><iframe loading="lazy" src="https://www.loom.com/embed/b74ed3c77fe74ef4a4fa4fcc2b247699?sid=15db74ca-5f63-401a-bdac-a86ef00ecab5" title="Environment setup walkthrough video" frameborder="0" webkitallowfullscreen mozallowfullscreen allowfullscreen style="position: absolute; top: 0; left: 0; width: 100%; height: 100%;"></iframe></div>

It's a long, but useful video. In addition to walking you through the setup stages, it gives you some command-line tips and tricks, and shows you the various Jupyter Notebook interfaces you can choose between (JupyterLab, Notebook, Notebook Classic, VSCode). Here are some relevant timestamps:

- [2:40](https://www.loom.com/share/b74ed3c77fe74ef4a4fa4fcc2b247699?t=160): Downloading and running the Miniforge3 installer, creating the `eecs245` conda environment
- [9:00](https://www.loom.com/share/b74ed3c77fe74ef4a4fa4fcc2b247699?t=540): Cloning the course GitHub repository
- [11:25](https://www.loom.com/share/b74ed3c77fe74ef4a4fa4fcc2b247699?t=685): Launching JupyterLab
- [12:28](https://www.loom.com/share/b74ed3c77fe74ef4a4fa4fcc2b247699?t=748): Jupyter Notebook basics and the autograder
- [22:09](https://www.loom.com/share/b74ed3c77fe74ef4a4fa4fcc2b247699?t=1329): Restarting the kernel and submitting to Pensive
- [24:53](https://www.loom.com/share/b74ed3c77fe74ef4a4fa4fcc2b247699?t=1493): JupyterLab, Jupyter Notebook, Jupyter Notebook Classic, VSCode, and Bash Profiles
- [29:25](https://www.loom.com/share/b74ed3c77fe74ef4a4fa4fcc2b247699?t=1765): Verifying public tests pass on Pensive

Here, we'll detail how to:
1. Download Jupyter Notebooks and set up the correct Python packages on your computer, i.e. set up your "programming environment".
1. Access the latest versions of assignments from our course GitHub repository.

We'll use the command-line (Terminal on macOS and Linux, or WSL on Windows) here extensively. This tutorial contains all of the commands you'll need to follow, but if you'd like more details, you can check out the [EECS 280 Command-Line Tutorial](https://eecs280staff.github.io/tutorials/cli.html).

### Step 0: If using Windows, install WSL

If you're using macOS or Linux, you can skip to Step 1.

If you're using a Windows machine, you'll need to install the Windows Subsystem for Linux (WSL). This will run an Ubuntu Linux guest virtual machine on your Windows computer, giving you access to a Terminal that behaves the same way as on macOS and Linux. Follow the [EECS 280 tutorial on how to install and use it](https://eecs280staff.github.io/tutorials/setup_wsl.html) then come back here.

### Step 1: Install `mamba`
{: #install-mamba }
    
1. Download the `mamba` installer. To do this, open your Terminal and run:

    ```
    curl -L -O "https://github.com/conda-forge/miniforge/releases/latest/download/Miniforge3-$(uname)-$(uname -m).sh"
    ```

    This will place a file named something like `Miniforge3-Darwin-arm64.sh` wherever you ran the command. If you get an error saying `command not found: curl`, replace `curl -L -O` with `wget` and rerun the same command.

2. Run the installer. To do this, immediately after the last command, run:

    ```
    bash Miniforge3-$(uname)-$(uname -m).sh
    ```

When you're asked `"Do you wish to update your shell profile..."`, **type `yes` and hit enter.** If you accidentally say `no`, run the command `bash Miniforge3-$(uname)-$(uname -m).sh` again.

Now, if you restart your Terminal, it should show `(base)` at the start of each line. This is telling you you're in the base, or default, `conda` environment.

{: .yellow }
Run into an error saying `ERROR: File or directory already exists: /Users/<username>/miniforge3`? Check out [the Troubleshooting section below](#issue-error-file-or-directory-already-exists-usersusernameminiforge3-when-setting-up-environment).

### Step 2: Download [`environment.yml`](../resources/environment.yml)

[Download environment.yml](../resources/environment.yml){:download="environment.yml"} before continuing. This file contains the necessary details to configure your environment. If you take a look at it, you'll see that it contains a specific Python version (`python=3.10`) along with specific package versions (like `pandas==2.1.4` and `scikit-learn==1.5.1`, for example).

### Step 3: Create a new `conda` environment

To create the environment, in your Terminal, run:

```
mamba env create -f environment.yml
```

Note that if you put `environment.yml` in your Downloads or Desktop folder, you should replace `environment.yml` with the path to the file, for example: `mamba env create -f /Users/yourusername/Desktop/environment.yml`. Otherwise, you might get an error saying `environment.yml` does not exist. Alternatively, you can `cd` to the directory on your computer in which `environment.yml` lives before running the above command. For example, if `environment.yml` is in your Downloads folder, run `cd Downloads` and then the command above.

This step may take several minutes, and that's fine!

{: .yellow }
**If you get an error using `mamba`, replace `mamba` with `conda` in the command above and the commands below.** `conda` and `mamba` are interchangeable; `mamba` is just faster.

### Step 4: Activate the environment

To do so, run:

```
mamba activate eecs245
```

_Where did the name `eecs245` come from, you might ask? We defined it for you at the top of `environment.yml` with `name: eecs245`._

If you get an error saying `mamba` isn't defined, try closing and reopening your Terminal first and then rerunning the command. If that doesn't work, then try replacing `mamba` with `conda`.

{: .yellow }
**The four steps above only need to be run once!**


Now, every time you work on assignments for this class, to activate your environment, just run:

```
mamba activate eecs245
```

in your Terminal. If you need to install any packages into your `eecs245` environment using `mamba install` or `pip install`, make sure to activate the environment first.

### Launching Jupyter Notebooks

There are a few different-looking IDEs in the Jupyter universe, all built on JupyterLab, **all of which you run in your browser (e.g. Google Chrome)**. You can launch each one with a different command in your Terminal:

- JupyterLab is a full-fledged IDE that allows you to open multiple notebooks in a single browser window, along with a text editor and embedded Terminal. To launch it, use `jupyter lab`.
- Jupyter Notebook is a more simplistic-looking interface that shows you just one document at a time, without a file explorer on the side. To launch it, use `jupyter notebook`.
- Jupyter Notebook Classic is the older, more classic Jupyter Notebook interface from before the JupyterLab era. To launch it, use `jupyter nbclassic`.

{: .yellow }
In some cases, launching a Jupyter notebook from the integrated VSCode Terminal may lead to dependency issues, where `otter`, `numpy`, `pandas`, and other modules may not be able to be imported. To fix this, run commands like `jupyter notebook` from the Terminal app, not the VSCode integrated Terminal.

You can launch the other two interfaces from JupyterLab, by clicking "Open In" in the top right corner of the screen. Suraj personally uses Jupyter Notebook Classic out of habit, but you're encouraged to try out all three and decide which one works best for you.

You can also use [VSCode](https://code.visualstudio.com/) (not the same as Visual Studio) to access your Jupyter Notebooks. If you'd like to do this, then **you’ll need to make sure to activate your `eecs245` conda environment within your notebook in VSCode**. Here’s how to do that.
1. Open a Jupyter Notebook in VSCode.
2. Click "Select Kernel" in the top right corner of the window.
3. Click "Python Environments" in the toolbar that appears in the middle.
4. Finally, click "eecs245 (Python 3.10.14)".

### Accessing assignments using Git
{: #course-git }

Install [Git](https://git-scm.com/) to download assignments and pull updates.

Git is a *version control system*. In short, it is used to keep track of
the history of a project. With Git, you can go back in time to any
previous version of your project, or even work on two different versions
(or \"branches\") in parallel and \"merge\" them together at some point
in the future. We\'ll stick to using the basic features of Git in EECS 245.

There are Git GUIs, and you can use them for this class. You can also
use the command-line version of Git. To get started, you\'ll need to
"clone" the [Winter 2027 course repository](https://github.com/eecs245/wn27-code).

    git clone https://github.com/eecs245/wn27-code.git eecs245-code

This will copy the repository to a directory on your computer. You should only need to do this once. (If you're doing this before the first lab, the repository will be pretty empty, and that's fine.)

Moving forward, to bring in the latest version of the repository, in your local repository, run:

```
git pull
```

This will **not** overwrite your work. In fact, Git is designed to make it very difficult
to lose work (although it\'s still possible!).

### Summary
{: #local-summary }

After setting up your environment and running `git clone` once, here's all you need to do to get started on an assignment if using Jupyter Notebooks/JupyterLab:

1. Open your Terminal.
2. Run `mamba activate eecs245` to activate your environment.
3. `cd` to the directory where your local copy of the course repository is stored. The command above names your local folder `eecs245-code`, so you might run something like `cd Desktop/EECS245/eecs245-code` if you made an `EECS245` folder on your Desktop to store course materials.
4. Once you're in `eecs245-code`, run `git pull` to get the latest version of the course materials.
5. Open a Jupyter Notebook/JupyterLab instance by running `jupyter notebook` or `jupyter lab` in your Terminal, or open in VSCode.

If using VSCode, you activate your environment directly in VSCode as we described above (so steps 1-3 aren't necessary), but you still need to run `git pull` in your Terminal. (The VSCode integrated Terminal works too.)

---

## FAQs: Local Setup
{: #local-faqs }

### Issue: `ERROR: File or directory already exists: /Users/<username>/miniforge3` when setting up environment
{:.no_toc}

In Step 1 of the setup instructions, after running `bash Miniforge3-$(uname)-$(uname -m).sh` in your Terminal, you may see:

```
ERROR: File or directory already exists: /Users/<username>/miniforge3
If you want to update an existing installation, use the -u option.
```

This may happen if you've installed conda in the past through a different technique.

The easiest solution is to open the folder `/Users/<username>/miniforge3` and rename it to something else, like `/Users/<username>/miniforge3-old`, and then rerun `bash Miniforge3-$(uname)-$(uname -m).sh` once again.

### Issue: Libraries not importing correctly in Jupyter Notebook after successful installation
{:.no_toc}

*Problem:*
A student completed the setup process but encountered issues with importing libraries in Jupyter Notebook. Although the `eecs245` environment was active, the versions of the libraries did not match those specified in `environment.yml`. The `environment.yml` was confirmed to be in the correct directory.

*Cause:*
The issue can arise for two reasons:
1. Jupyter was launched from the VSCode integrated Terminal. To resolve this, try opening Jupyter from the system Terminal, not the one in VSCode.
2. Jupyter was previously installed using `pip`, causing the system to use the Jupyter binary located in `~/.local/bin` instead of the one associated with the `eecs245` environment. This occurred due to `~/.local/bin` being prioritized in the system’s `$PATH`. (You can check this by running `echo $PATH`). The rest of this FAQ concerns this second issue.

*Resolution:*
1. Confirm the problem by running `import sys; print(sys.executable)` in a Jupyter Notebook, which revealed that the incorrect Python executable (`/usr/bin/python`) was being used instead of `miniforge3/envs/eecs245/bin/python` (which is the Python installed in the `eecs245` environment).
2. Uninstall the old versions of Jupyter with `pip uninstall notebook` and `pip uninstall jupyter`. This worked, but the binaries remained in `~/.local/bin`. These were manually removed by `cd`-ing to `~/.local/bin` and running `rm jupyter*`. WARNING: this is dangerous, so only run this if you're confident you're deleting the right files.
3. Reinstall Jupyter using `conda install jupyter` and `conda install notebook`, which corrected the issue.
4. [Not everyone will see this error] Finally, an error related to `matplotlib` and `pyparsing` was resolved by running `pip uninstall pyparsing` followed by `pip install pyparsing`.

*Takeaway*: If it looks like the wrong libraries/programs are running, confirm that by running commands like `which jupyter`, `sys.executable`, and `echo $PATH`. Use that information to what to remove or install.

### Issue: `(base)` not appearing in Terminal
{:.no_toc}

If it doesn't look like the `(base)` conda environment doesn't seem active, you may have installed `conda` in the past without updating your shell profile. The initial install probably didn't get to that step last time because conda was already installed. If that's the case,
- Open the user folder on your computer and rename the `miniforge3` folder to `miniforge3-old`.
- Try running the instructions again: `bash Miniforge3-$(uname)-$(uname -m).sh`, wherever you have the Miniforge3 installer downloaded.
- When you do it this time, it should ask you about updating your shell profile.

### Issue: "Operation not permitted" when accessing `environment.yml`
{:.no_toc}

Your Terminal may not be able to access files on, say `Desktop`, `Downloads`, or `Documents` where `environment.yml` is stored. Try moving `environment.yml` to another folder and trying again.

### Issue: Wanting to exit `(base)` on Terminal
{:.no_toc}

With `mamba` installed, your Terminal will permanently say `(base)`, at least for the rest of the semester. There's a command you can run to get rid of that, too, but when you do that you won't be able to `conda activate eecs245` anymore. You can still use your Terminal as normal even if it says `(base)`. Here's are [instructions](https://docs.anaconda.com/anaconda/install/uninstall/) to uninstall conda entirely.

### Issue: JupyterLab not automatically launching on Windows
{:.no_toc}

See [here](https://stackoverflow.com/questions/52691835/wsl-ubuntu-how-to-open-localhost-in-browser-from-bash-terminal/62275293#62275293) for the fix.

### Issue: Can't access the JupyterLab debugger
{:.no_toc}

A student on Ed once asked:

> Is there a way to do line by line debugging in Jupyter Notebooks? I want to be able to see the values of the code I'm running as it runs in each cell.

There's actually a debugger built into JupyterLab. You might be able to access it here, by clicking the bug:

<center>
<img src="../assets/site-images/debugger.png" alt="JupyterLab toolbar highlighting the debugger icon" width="50%">
</center>

Unfortunately, it is often greyed out by default. To enable it, go to this file on your computer, but replace `surajrampure` with your username:

```
/Users/surajrampure/miniforge3/envs/eecs245/share/jupyter/kernels/python3/kernel.json
```

Open it, and edit `"debugger": false` to be `"debugger": true`. Once you save and close the file, and restart JupyterLab, the debugger should work!

### Issue: Tests that should be passing are failing and displaying `np.True_`
{:.no_toc}

You may have the wrong version of `numpy` installed, likely because you ran `pip install numpy` in the past. In a notebook cell, run `!pip install numpy==1.26.0`, then restart your kernel and try again. From the Terminal, `pip install numpy==1.26.0` will suffice.

### Issue: Getting a `RecursionError` when running `grader.check`
{:.no_toc}

This is a convoluted issue. See [here](https://github.com/ucbds-infra/otter-grader/issues/480) for more details, but to fix it, open the following directory:

```
/Users/<username>/miniforge3/envs/eecs245/lib/python3.10/site-packages/
```

and delete the following file (it may not be named exactly this, but it will involve `pdb`, `hijack`, and `.pth`):

```
PDBPP_HIJACK_PDB.pth
```

Then, try restarting your kernel and running all of your cells again.

### Issue: Git merge conflict
{:.no_toc}

From time to time, you may see an error like this when you try to `git pull` our course repository:

```
error: Your local changes to the following files would be overwritten by merge:
        homeworks/hw01/hw01.ipynb
Please commit your changes or stash them before you merge.
Aborting
```

This happens when we've made changes to assignments after we've released them. We only do this in rare situations, since we want to avoid these merge conflicts. But, there are a few ways you can fix them.

- One solution: Rename the conflicting files. In the above example, you could rename `hw01.ipynb` to `hw01-old.ipynb`. Then, once you `git pull`, `hw01.ipynb` will contain the "new" version of Homework 1. You could either copy your work over to the new version, or check Ed/the course website for any clarifications on the differences.
- Another solution: If (and only if!) you don't have any important changes locally, and are okay with replacing the version of the conflicting file with our new version, run `git stash`, then `git pull`.

</section>

<script defer src="{{ '/assets/js/setup-tabs.js' | relative_url }}"></script>

{% endcomment %}
