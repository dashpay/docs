.. meta::
   :description: Description of dashmate features and usage
   :keywords: dash, wallet, core, platform, evonode, masternodes, dashmate

.. _dashmate:

========
Dashmate
========

Dashmate is a universal tool designed to help you set up and run Dash
masternodes in a containerized environment. It is also an ideal tool to quickly
and easily set up and run a development network on your local system.

.. figure:: img/dashmate.gif
   :align: center

   Setting up a testnet evonode using dashmate

.. _dashmate-full-install:

Installation
============

This guide describes how to download, install and use dashmate on for Linux. The guide is written
for Ubuntu 22.04 x64 LTS, but the steps should be similar for other Linux distributions.

.. _dashmate-dep-install:

Install dependencies
--------------------

Install and configure Docker::
   
   curl -fsSL https://get.docker.com -o get-docker.sh && sh ./get-docker.sh
   sudo usermod -aG docker $USER
   newgrp docker

.. _dashmate-install:

Install dashmate
----------------

On Debian and Ubuntu, use Dash's signed apt repository for mainnet masternodes. Linux, macOS
and Windows packages are also available on the `GitHub releases page
<https://github.com/dashpay/platform/releases/latest>`__.

.. _dashmate-install-apt:

Dash apt repository
^^^^^^^^^^^^^^^^^^^

The ``stable`` suite provides final releases for amd64 and arm64. Add the repository once.
This block checks the signing key's SHA-256 before installing it and stops on error::

   (
   set -e
   keyring=$(mktemp)
   trap 'rm -f "$keyring"' EXIT
   curl --proto '=https' -fsSL https://apt.services.dash.org/dashmate/dashmate-archive-keyring.gpg -o "$keyring"
   echo "08006df56f24e282f19012a29e539dad431654abefefd697832ac61918b01230  $keyring" | sha256sum -c -
   sudo install -d -m 0755 /etc/apt/keyrings
   sudo install -m 0644 "$keyring" /etc/apt/keyrings/dashmate-archive-keyring.gpg
   sudo tee /etc/apt/sources.list.d/dashmate.sources > /dev/null <<'EOF'
   Types: deb
   URIs: https://apt.services.dash.org/dashmate
   Suites: stable
   Components: main
   Architectures: amd64 arm64
   Signed-By: /etc/apt/keyrings/dashmate-archive-keyring.gpg
   EOF
   sudo apt update
   )

To check the primary key fingerprint, run ``gpg --show-keys /etc/apt/keyrings/dashmate-archive-keyring.gpg``
(from the ``gnupg`` package). The fingerprint is ``A5F9 0926 475E F253 46DC E268 36EF 5BF8 53D1 00FE``.

On a **new host**, install dashmate::

   sudo apt update && sudo apt install dashmate

Check the installed version with ``dashmate --version``. For a running node, follow
:ref:`dashmate-node-update` so the new package is downloaded before you stop the node.

From 5.1.0-rc.2 onward, the Debian package ships the source file and keyring shown above.
It also installs ``/etc/apt/preferences.d/dashmate.pref``, which limits apt's package
selection from this repository to dashmate. Keep the source file as shown so dpkg can take
it over without prompting. Removing the package leaves these files in place. Purging it
removes them.

.. _dashmate-install-testing:

Following prereleases
^^^^^^^^^^^^^^^^^^^^^

To follow betas and release candidates as well as final releases, add the ``testing`` suite
in its own source file. For development builds, use ``Suites: dev`` in the block below.
Both sources use the package's keyring, so a key renewal applies to both::

   (
   set -e
   if [ ! -e /etc/apt/keyrings/dashmate-archive-keyring.gpg ]; then
     keyring=$(mktemp)
     trap 'rm -f "$keyring"' EXIT
     curl --proto '=https' -fsSL https://apt.services.dash.org/dashmate/dashmate-archive-keyring.gpg -o "$keyring"
     echo "08006df56f24e282f19012a29e539dad431654abefefd697832ac61918b01230  $keyring" | sha256sum -c -
     sudo install -d -m 0755 /etc/apt/keyrings
     sudo install -m 0644 "$keyring" /etc/apt/keyrings/dashmate-archive-keyring.gpg
   fi
   sudo tee /etc/apt/sources.list.d/dashmate-testing.sources > /dev/null <<'EOF'
   Types: deb
   URIs: https://apt.services.dash.org/dashmate
   Suites: testing
   Components: main
   Architectures: amd64 arm64
   Signed-By: /etc/apt/keyrings/dashmate-archive-keyring.gpg
   EOF
   sudo rm -f /etc/apt/keyrings/dashmate-testing-archive-keyring.gpg
   sudo apt update
   )

On a new host, install dashmate with ``sudo apt install dashmate``. The package adds the
``stable`` source automatically. With both suites enabled, apt selects the highest
version either offers. On a running node, continue with :ref:`dashmate-node-update`.

To stop following prereleases, remove the extra source and any key or pin left by earlier
instructions. Keep the shared keyring for ``stable``. The installed version stays in place
until ``stable`` offers a newer version::

   sudo rm -f /etc/apt/sources.list.d/dashmate-testing.sources \
     /etc/apt/keyrings/dashmate-testing-archive-keyring.gpg \
     /etc/apt/preferences.d/dashmate-testing.pref
   sudo apt update

If earlier instructions led you to edit ``dashmate.sources``, restore its ``Suites: stable``
line. When purging dashmate, remove the extra source as above so apt does not look for its
deleted keyring.

.. _dashmate-install-deb:

Debian package
^^^^^^^^^^^^^^

As an alternative to setting up apt first, download a package from GitHub. Run the download
and install steps in the same shell. Packages from 5.1.0-rc.2 onward add the apt repository
for :ref:`future updates <dashmate-node-update>`. This block selects the latest final release for your
architecture, downloads it into a private directory and verifies it against that release's
``SHA256SUMS``::

   DASHMATE_DEB=""
   DASHMATE_DEB_URL="$(curl -fsSL https://api.github.com/repos/dashpay/platform/releases/latest \
     | grep -o "https://[^\"]*_$(dpkg --print-architecture)\.deb" \
     | head -n 1)"
   DASHMATE_DEB_DIR="$(mktemp -d)"
   if [ -n "$DASHMATE_DEB_URL" ] && [ -n "$DASHMATE_DEB_DIR" ] && [ -d "$DASHMATE_DEB_DIR" ] \
     && curl -fL -o "$DASHMATE_DEB_DIR/$(basename "$DASHMATE_DEB_URL")" "$DASHMATE_DEB_URL" \
     && curl -fL -o "$DASHMATE_DEB_DIR/SHA256SUMS" "$(dirname "$DASHMATE_DEB_URL")/SHA256SUMS" \
     && (cd "$DASHMATE_DEB_DIR" && awk -v f="$(basename "$DASHMATE_DEB_URL")" '$2 == f' SHA256SUMS | sha256sum -c -); then
     DASHMATE_DEB="$DASHMATE_DEB_DIR/$(basename "$DASHMATE_DEB_URL")"
     echo "Downloaded $DASHMATE_DEB"
   else
     echo "Could not download and verify the dashmate package. Try again later." >&2
   fi

.. _dashmate-install-deb-prerelease:

Downloading a prerelease package
"""""""""""""""""""""""""""""""""

For a specific prerelease, copy the link to the ``.deb`` for your architecture from its
`GitHub release <https://github.com/dashpay/platform/releases>`__.
Run ``dpkg --print-architecture`` to check the architecture. Replace the example URL below
with the link you copied. Releases before 5.1.0-rc.1 do not provide ``SHA256SUMS``::

   DASHMATE_DEB=""
   DASHMATE_DEB_URL="https://github.com/dashpay/platform/releases/download/v5.1.0-rc.2/dashmate_5.1.0.rc.2-1_amd64.deb"
   DASHMATE_DEB_DIR="$(mktemp -d)"
   if [ -n "$DASHMATE_DEB_DIR" ] && [ -d "$DASHMATE_DEB_DIR" ] \
     && curl -fL -o "$DASHMATE_DEB_DIR/$(basename "$DASHMATE_DEB_URL")" "$DASHMATE_DEB_URL" \
     && curl -fL -o "$DASHMATE_DEB_DIR/SHA256SUMS" "$(dirname "$DASHMATE_DEB_URL")/SHA256SUMS" \
     && (cd "$DASHMATE_DEB_DIR" && awk -v f="$(basename "$DASHMATE_DEB_URL")" '$2 == f' SHA256SUMS | sha256sum -c -); then
     DASHMATE_DEB="$DASHMATE_DEB_DIR/$(basename "$DASHMATE_DEB_URL")"
     echo "Downloaded $DASHMATE_DEB"
   else
     echo "Could not download and verify the dashmate package. Check the link and try again." >&2
   fi

.. _dashmate-install-deb-file:

Installing the downloaded package
"""""""""""""""""""""""""""""""""

After the download prints ``Downloaded``, install the verified file by path::

   if [ -n "$DASHMATE_DEB" ] && [ -f "$DASHMATE_DEB" ]; then
     sudo apt install "$DASHMATE_DEB"
   else
     echo "No downloaded dashmate package found, so nothing was installed. Run the download step again in this shell." >&2
   fi

.. note:: apt may report ``N: Download is performed unsandboxed as root`` because the
   ``_apt`` user cannot read the private directory. This notice alone does not indicate an
   installation failure.

.. _dashmate-install-npm:

Node package
^^^^^^^^^^^^

.. warning:: This installation option is not recommended for mainnet masternodes. On Debian and Ubuntu, use the
   :ref:`Dash apt repository <dashmate-install-apt>`.

.. dropdown:: Node.js dashmate install

   To install the NodeJS package, it is necessary to install NodeJS first. We recommend
   installing it using `nvm <https://github.com/nvm-sh/nvm#readme>`__::

     curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.5/install.sh | bash
     source ~/.bashrc
     nvm install 24

   Once NodeJS has been installed, use npm to install dashmate::

      npm install -g dashmate

.. _dashmate-wizard-walkthrough:

Masternode setup
================

Dashmate is primarily recommended for setting up Evolution masternodes (evonodes). With the
exception of a few minor extra steps for evonodes, the process is identical for evonodes and regular
masternodes. Complete the steps in the sections below to set up your node or follow along with this
step-by-step tutorial.

.. raw:: html

    <div style="position: relative; padding-bottom: 56.25%; height: 0; margin-bottom: 1em; overflow: hidden; max-width: 100%; height: auto;">
        <iframe src="https://www.youtube-nocookie.com/embed/973E4knShBA" frameborder="0" allowfullscreen style="position: absolute; top: 0; left: 0; width: 100%; height: 100%;"></iframe>
    </div>

To begin masternode setup, run ``dashmate setup`` to start the interactive wizard::

   dashmate setup

Set Network and Node type
-------------------------

.. figure:: img/1-dashmate-setup.png
   :align: center
   :width: 90%

   Select the testnet network preset

.. figure:: img/2-select-node-type.png
   :align: center
   :width: 90%

   Create an Evolution masternode

Select **No** to register a new masternode or **Yes** to import information
about an existing masternode.

.. figure:: img/3-already-registered.png
   :align: center
   :width: 90%

   Set up a new masternode

If registering a new masternode, jump to the :ref:`defining keys and addresses
<dashmate-define-keys-addresses>` section next.

Import existing Core data
-------------------------

.. note:: The following step only applies when migrating an existing masternode into dashmate.

If you chose to import an existing masternode in the previous step, you will be prompted for the
location of your existing installation. 

.. figure:: img/4a-import-existing-data.png
   :align: center
   :width: 90%

   Import existing data

.. figure:: img/4b-import-existing-data-path.png
   :align: center
   :width: 90%

   Enter existing Core data directory

.. figure:: img/4c-import-existing-data-complete.png
   :align: center
   :width: 90%

   Core data import complete

Once the Core data has been imported, jump to the :ref:`configure communication
<dashmate-configure-communication>` section.

.. _dashmate-define-keys-addresses:

Define Keys and Addresses
-------------------------

.. figure:: img/4-wallet-for-keys.png
   :align: center
   :width: 90%

   Store masternode keys in Dash Core

Enter the requested information from your :hoverxref:`collateral funding
transaction <evonode-send-collateral>`. You can find these values using Dash Core's
:hoverxref:`masternode outputs <evonode-mn-outputs>` command.

.. figure:: img/5b-collateral-info-completed.png
   :align: center
   :width: 90%

   Enter collateral transaction information

Enter the owner, voting, and payout addresses you :hoverxref:`generated using
Dash Core <evonode-get-addresses>` or your selected wallet.

.. figure:: img/6b-mn-addresses-completed.png
   :align: center
   :width: 90%

   Enter masternode addresses

Enter an operator BLS private key. You can enter one you have created (e.g.
:hoverxref:`using Dash Core <evonode-bls-generation>`) or received from a hosting
provider. Optionally, use the one automatically generated by dashmate.

If a portion of the masternode rewards are intended to go to the operator
directly, set the reward share percentage also.

.. figure:: img/7-bls-operator-key.png
   :align: center
   :width: 90%

   Enter operator information

.. note:: The following step only applies to Evolution masternodes. Regular masternodes 
          do not require a Platform node key since they do not host Platform services.

Enter a Platform node key. You can enter one :hoverxref:`you have created
<evonode-generate-platform-node-id>` or received from a hosting provider.
Optionally, use the one automatically generated by dashmate.

.. figure:: img/8-ed25519-platform-key.png
   :align: center
   :width: 90%

   Enter the Platform node key

.. _dashmate-configure-communication:

Configure communication
-----------------------

Dashmate will automatically detect the external IP address and select the
default ports for the network you are setting up. You can modify these values if
necessary for a specific reason, but typically the defaults should be used.

.. figure:: img/9-ip-and-ports.png
   :align: center
   :width: 90%

   Enter connection information

Register the masternode
-----------------------

Copy the provided protx command and run it using dash-cli or the Dash Core
console. Do note that your payout address must have a balance for the
registration process to be successful, so remember to send some DASH
to this address before you begin registration.

Select **Yes** after the command has been run successfully. If you
receive an error, select **No** to go back through the previous steps and review
details.

.. figure:: img/10b-protx-command-successful.png
   :align: center
   :width: 90%

   Run the registration command

.. _dashmate-enable-ssl:

Enable SSL
----------

.. note:: The following step only applies to evonodes. Regular masternodes do not
   require an SSL certificate since they do not host Platform services.

Dash Platform requires SSL for communication. Dashmate provides several options
for obtaining the required SSL certificate.

.. warning:: Self-signed certificates cannot be used on mainnet. When setting
   up a mainnet evonode, **ZeroSSL** and **File on disk** are the only options available.

.. figure:: img/11a-ssl-config-zerossl.png
   :align: center
   :width: 90%

   Configure SSL

Once the configuration is complete, a summary showing the network and type of
node configured is displayed. This summary includes important parameters and
information on how to proceed.

.. warning::

   The BLS operator private key and Platform Node key must be backed up and kept secure.

.. figure:: img/12-configuration-complete.png
   :align: center
   :width: 95%

   Configuration complete! 🎉

Start the node
--------------

Start your node as follows::

   dashmate start

.. note::

   When starting a node for the first time, dashmate will download the
   Docker images required for each service. The time required for this
   one-time download will depend on the available bandwidth but typically
   should complete within a few minutes.

.. _dashmate-node-operation:

Dashmate node operation
=======================

You can manage your masternode status, configuration, and running state entirely
from within dashmate. Use the built-in help system to learn more:

- ``dashmate --help``
- ``dashmate <command> --help``

.. figure:: img/dashmate-help.png
   :width: 90%

   Dashmate displaying top-level help output

Start or restart node
---------------------

To start your dashmate node, run::

   dashmate start

To restart your dashmate node, run::

   dashmate restart

Stop node
---------

To stop your dashmate node, run::

   dashmate stop

Node status
-----------

You can check the status of your masternode using the various ``dashmate
status`` commands as follows::

  dashmate status
  dashmate status core
  dashmate status host
  dashmate status masternode
  dashmate status platform
  dashmate status services

.. figure:: img/dashmate-status.png
   :width: 350px

   Dashmate displaying a range of status output

.. _dashmate-node-update:

Node update
-----------

The dashmate package provides the CLI. The ``dashmate update`` command updates the node's
container images. Use the procedure for the way you installed the CLI.

Debian and Ubuntu
^^^^^^^^^^^^^^^^^

**Upgrading a 5.0.x host or another version older than 5.1.0-rc.2?** If
``/etc/apt/sources.list.d/dashmate.sources`` is missing, :ref:`add the repository
<dashmate-install-apt>` once. Run only the block that adds the source and refreshes apt.
Leave the node running and continue below. Alternatively, :ref:`download and verify a
GitHub package <dashmate-install-deb>` before stopping the node, then :ref:`install that
file <dashmate-install-deb-file>` after stopping. After installation, continue with
:ref:`dashmate-update-start`. Packages from 5.1.0-rc.2 onward set up the repository for
future updates.

.. _dashmate-update-deb-prerelease:

To include prerelease candidates, :ref:`enable the testing suite <dashmate-install-testing>`
before checking for a new version.

Run each step in the **same shell** and stop at the first failure. Keep the node running
while apt refreshes its indexes and downloads the candidate package. The option
``--error-on=any`` stops the update if any configured repository fails to refresh. Fix or
disable the failing repository and retry. A general ``sudo apt upgrade`` can install the
package while the node is running. Use this download step instead::

   DASHMATE_VERSION=""
   if sudo apt update --error-on=any; then
     DASHMATE_INSTALLED="$(dpkg-query -W -f='${Version}' dashmate)"
     DASHMATE_CANDIDATE="$(LC_ALL=C apt-cache policy dashmate | awk '$1 == "Candidate:" { print $2 }')"
     if [ -n "$DASHMATE_INSTALLED" ] && [ -n "$DASHMATE_CANDIDATE" ] \
       && dpkg --compare-versions "$DASHMATE_CANDIDATE" gt "$DASHMATE_INSTALLED"; then
       if sudo apt install --only-upgrade --download-only "dashmate=$DASHMATE_CANDIDATE"; then
         DASHMATE_VERSION="$DASHMATE_CANDIDATE"
         echo "Downloaded dashmate $DASHMATE_VERSION"
       else
         echo "Could not download dashmate $DASHMATE_CANDIDATE. Leave the node running and try again later." >&2
       fi
     else
       echo "No new dashmate package: apt offers none newer than ${DASHMATE_INSTALLED:-the installed one}. Leave the node running and skip the install step."
     fi
   else
     echo "apt update failed. Leave the node running, fix the error and try again." >&2
   fi

* **No new dashmate package** — leave the node running and run ``dashmate update``.
  Check the result for every service. If the command fails or a service reports ``error``,
  leave the node running, fix the error and retry. Once the command succeeds with no
  errors, run ``dashmate restart`` if any service reported ``updated`` on this or an
  earlier attempt. If every service was already ``up to date``, the update is complete.
* **Download or refresh failed** — leave the node running, fix the error and retry the
  download.
* **Downloaded** — stop the node with ``dashmate stop``. If stopping fails, restore the
  node with ``dashmate start`` and investigate before installing. After a successful
  stop, install the exact version apt cached::

   if [ -n "$DASHMATE_VERSION" ]; then
     sudo apt install --only-upgrade --no-download "dashmate=$DASHMATE_VERSION"
   else
     echo "No downloaded dashmate version found, so nothing was installed. Run the download step again in this shell." >&2
   fi

Continue with :ref:`dashmate-update-start`.

Node package (npm)
^^^^^^^^^^^^^^^^^^

In the shell you use to manage the running node, record the Node.js version, the path
to the working CLI and the dashmate package version shown by npm::

   node --version
   command -v dashmate
   npm prefix -g
   npm ls -g --depth=0 dashmate
   dashmate --version

Check that the CLI is at ``$(npm prefix -g)/bin/dashmate`` and reports the release shown
by npm. Keep this shell open for stopping the node and for recovery.

Dashmate 5.1.1 requires Node.js 24 or later. If your current runtime meets the target
release's requirements, use the current shell for installation. To move from an older
runtime (such as Node.js 20 from an earlier guide), open a **second shell** as the same
user while the node is running. In the second shell, run ``command -v nvm``. If it prints
nothing, follow the :ref:`nvm installation and shell-loading steps <dashmate-install-npm>`
in that shell. Once ``command -v nvm`` prints ``nvm``, run ``nvm install 24`` there. nvm
selects the installed runtime and its global npm directory in that shell. Use the second
shell for installation and keep the original shell on its working runtime.

In the **installation shell**, confirm the runtime and check the release and its Node.js
requirement before stopping the node. Run the commands one at a time and stop on error::

   node --version
   DASHMATE_TARGET=$(npm view dashmate@latest version)
   npm view "dashmate@$DASHMATE_TARGET" version engines.node

Once the runtime meets that requirement, run ``dashmate stop`` in the **original shell**.
If stopping fails, use the working CLI in that shell to restore the node with
``dashmate start`` and investigate. After a successful stop, install the selected release
in the **installation shell**::

   npm install -g "dashmate@$DASHMATE_TARGET"
   command -v dashmate
   npm prefix -g
   dashmate --version

Check that the selected executable is ``bin/dashmate`` under that npm prefix and reports
``$DASHMATE_TARGET``. Continue with :ref:`dashmate-update-start` in this shell. When
the node is running on the new release, use the same runtime in future shells. On a
dedicated node upgraded with nvm, run ``nvm alias default "$(nvm current)"`` in the
installation shell to make that exact version the default for the user. If other tools
need the old default, run ``nvm use`` with the exact installation runtime in each new
shell before running dashmate.

If installation or verification fails, return to the **original shell**. Check
``node --version``, ``command -v dashmate`` and ``dashmate --version`` against the
values you recorded. If the previous CLI still works and matches, run ``dashmate start``
there to restore service before retrying. If it is missing, broken or reports a different
release, fix the npm error and reinstall the recorded package version under the original
runtime with ``npm install -g dashmate@VERSION`` (replace ``VERSION`` with the version
from ``npm ls``). Verify the CLI path and version again before running ``dashmate start``.

.. _dashmate-update-start:

Verify the version and start the node
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

If apt failed, check the Debian package state and version::

   dpkg-query -W -f='${Status} ${Version}\n' dashmate

If the status is ``install ok installed`` and the previous version is still installed,
check that ``dashmate --version`` shows that release. Run ``dashmate start`` to restore
the node, fix the installation error and retry the upgrade. If the package is partly
installed, fix the error reported by apt. For an unpacked package awaiting configuration,
run ``sudo dpkg --configure dashmate``. If reinstallation is needed, repeat the install
from the cached version or the verified local file. Confirm that dpkg reports
``install ok installed`` before starting the node.

After a successful installation, run ``dashmate --version`` and check that it shows the
expected release. If it differs, check which executable ``command -v dashmate`` selects
before updating the images.

Run ``dashmate update`` to pull the node's images and check the result for every service.
When it succeeds with no ``error`` rows, run ``dashmate start``. If the command fails
or any service reports ``error`` after a successful package installation, run
``dashmate start`` to bring the node back up, then fix the error and retry the image update.
After a successful retry, run ``dashmate restart`` if new images were pulled while the
node was running.

Troubleshooting
===============

.. warning::

   Only enable logs if you have :ref:`configured log rotation <dashmate-log-rotation>` to avoid
   running out of disk space.

The following sections describe how to enable log rotation, set up file logging for Core and
Platform, adjust log levels, and collect the logs for analysis.

Dashmate log overview
---------------------

Dashmate logs for each service are stored within its Docker container. Although this is typically
sufficient, more advanced options are sometimes needed to adjust the log level, output format,
or destination. Several cases include when you need to: 

* Modify the level of detail provided in the logs (e.g., debug vs info)
* Provide data to a log server (e.g., `Elasticsearch <https://www.elastic.co/elasticsearch>`_)
* Store persistent file logs external to the Docker containers
* Use log monitoring tools to track service health

For example, since the default dashmate logs are only stored in the Docker containers, they are lost
if the container is removed for some reason (new Docker image, dashmate reset, failure, etc.).
Therefore, you may want to store persistent log files external to Docker while troubleshooting an
issue to ensure valuable log data cannot be lost.

.. _dashmate-log-rotation:

Set up log rotation
-------------------

By default, dashmate logs are not written to the docker host file system. At times you may want to
write them to the host file system. Before enabling logging, it is important to configure log
rotation to avoid running out of disk space. 

Create a new logrotate configuration file for dashmate logs:

.. code-block:: shell

   sudo nano /etc/logrotate.d/platform-logs

Paste in the following configuration and replace the example path one that matches your system. This
example configuration rotates logs daily and retains seven historical files for each log file type.
Historical files are each limited to 1GB.

::

   /home/ubuntu/logs/*.log {
     rotate 7
     daily
     maxsize 1G
     missingok
     notifempty
     copytruncate
     compress
     delaycompress
   }

Press **Ctrl + X** to close the editor and **Y** and **Enter** save the file.

.. tip::

   For additional log rotation details, see `this configuration tutorial
   <https://www.digitalocean.com/community/tutorials/how-to-manage-logfiles-with-logrotate-on-ubuntu-22-04>`_
   or check out the `logrotate man pages
   <https://manpages.ubuntu.com/manpages/jammy/man8/logrotate.8.html>`_.

.. _dashmate-logs-core:

Configure Core logs
-------------------

Enable logging to file
^^^^^^^^^^^^^^^^^^^^^^

Use ``dashmate config set`` to configure a location for storing Core logs on the host file system.
Replace the example path with one that matches your system:

.. code-block:: shell

   dashmate config set core.log.filePath "/home/ubuntu/core-debug.log"

.. _dashmate-logs-core-debug:

Toggle debug logs
^^^^^^^^^^^^^^^^^

To enable debug logging for additional details, run the following command. Debug logs can be
turned off by setting the value back to ``false``:

.. code-block:: shell

   dashmate config set core.log.debug.enabled true

.. dropdown:: Advanced debug logging

   Dashmate supports some advanced debug log options provided by Dash Core. The following
   boolean ``core.log.debug`` settings correspond directly to the parameters described in the `Core
   documentation
   <https://docs.dash.org/projects/core/en/stable/docs/dashcore/wallet-arguments-and-commands-dashd.html#debugging-testing-options>`_:
   ``ips``, ``sourceLocations``, ``threadNames``, and ``timeMicros``.

   **Dashmate Debug Log Options**

   +-------------------------+---------------------------------------------------------------+
   | **Setting**             | **Description**                                               |
   +-------------------------+---------------------------------------------------------------+
   | ``ips``                 | Logs the IP addresses of incoming and outgoing connections    |
   +-------------------------+---------------------------------------------------------------+
   | ``sourceLocations``     | Logs the source locations (file and line number) for          |
   |                         | debugging information                                         |
   +-------------------------+---------------------------------------------------------------+
   | ``threadNames``         | Logs the names of the threads used for various operations     |
   +-------------------------+---------------------------------------------------------------+
   | ``timeMicros``          | Logs timestamps with microsecond precision for detailed       |
   |                         | performance analysis                                          |
   +-------------------------+---------------------------------------------------------------+
   | **Filter Option**       | **Description**                                               |
   +-------------------------+---------------------------------------------------------------+
   | ``includeOnly``         | Log only the specified categories (e.g., ``["net", "rpc"]``). |
   |                         | If empty, all categories will be logged                       |
   +-------------------------+---------------------------------------------------------------+
   | ``exclude``             | Excludes specified categories from logging (e.g., ``["rpc",   |
   |                         | "instantsend"]``)                                             |
   +-------------------------+---------------------------------------------------------------+

   .. code-block:: shell
      
      dashmate config set core.log.debug.ips true
      dashmate config set core.log.debug.includeOnly '["instantsend", "llmq"]'


View current log settings
^^^^^^^^^^^^^^^^^^^^^^^^^

To view the current Core log settings, run:

.. code-block:: shell

   dashmate config get core.log

Disable logging to file
^^^^^^^^^^^^^^^^^^^^^^^

To disable logging to a file outside the container, reset the log path to ``null``:

.. code-block:: shell

   dashmate config set core.log.filePath null

.. _dashmate-logs-platform:

Configure Platform logs
-----------------------

For troubleshooting flexibility, dashmate provides independent log configuration for the Platform
Gateway, Drive ABCI, and Tenderdash. Each service can be configured with the most helpful log level
and output format.

.. _dashmate-logs-platform-gateway:

Gateway logs
^^^^^^^^^^^^

The Platform gateway has two types of logs: service logs and access logs. Service logs are directed
to stdout, while access logs can be configured to go to stdout, stderr, or to a file. If all logs
are directed to stdout, the output will be a mixture of service and access data.

**Enable file logging**

Use ``dashmate config set`` to configure a location for storing Platform gateway access logs on the
host file system. The example below adds file logging while also keeping the default stdout logging.
Replace the example path with one that matches your system:

.. code-block:: shell

   dashmate config set platform.gateway.log.accessLogs '[
      {
         "type": "file",
         "format": "text",
         "path": "/home/ubuntu/logs/gateway.log",
         "template": null
      },      
      {
         "type": "stdout",
         "format": "text",
         "template": null
      }
   ]'

**Disable file logging**

To disable logging to a file, remove the file config from the accessLogs setting:

.. code-block:: shell

   dashmate config set platform.gateway.log.accessLogs '[
      {
         "type": "stdout",
         "format": "text",
         "template": null
      }
   ]'

**Change log level**

Platform gateway service logs support several levels of detail. In increasing order of detail they
are: ``critical``, ``error``, ``warn``, ``info`` (default), ``debug``, and ``trace``. To disable
service logs, set the log level to ``off``. 

The log level can be changed by using ``dashmate config set`` to update the
``platform.gateway.log.level`` value. For example, run these commands to change the gateway service
log level to debug on your dashmate node:

.. code-block:: shell

  dashmate config set platform.gateway.log.level debug
  dashmate restart --platform

**View log settings**

To view the current Platform gateway log settings, run:

.. code-block:: shell

   dashmate config get platform.gateway.log

.. _dashmate-logs-platform-abci:

Drive ABCI logs
^^^^^^^^^^^^^^^

**Enable file logging**

Use ``dashmate config set`` to configure a location for storing Platform ABCI logs on the host
file system. Replace the example path with one that matches your system:

.. code-block:: shell

   dashmate config set platform.drive.abci.logs '{
      "stdout": {
         "destination":"stdout",
         "level": "info",
         "format":"compact",
         "color":true
      }, 
      "file": {
         "destination": "/home/ubuntu/logs/drive-abci.log",
         "level": "info",
         "format": "compact",
         "color": true
      }
   }'

**Disable file logging**

To disable logging to a file, remove the file config from the logs setting:

.. code-block:: shell

   dashmate config set platform.drive.abci.logs '{
      "stdout": {
         "destination":"stdout",
         "level": "info",
         "format":"compact",
         "color":true
      }
   }'

**Change log level**

Drive ABCI logs support several levels of detail. In increasing order of detail they are: ``error``,
``warn``, ``info`` (default), ``debug``, and ``trace``. A logging specification string can also be
provided in the RUST_LOG format for more flexibility. To disable service logs, set the log level to
``silent``. 

The log level can be changed by using ``dashmate config set`` to update the
``platform.drive.abci.logs.*.level`` value. For example, run these commands to change the log levels
for file logging and stdout logging to debug on your dashmate node:

.. code-block:: shell

  dashmate config set platform.drive.abci.logs.file.level debug
  dashmate config set platform.drive.abci.logs.stdout.level debug
  dashmate restart --platform

**View log settings**

To view the current Platform gateway log settings, run:

.. code-block:: shell

   dashmate config get platform.drive.abci.logs

.. _dashmate-logs-platform-tenderdash:

Tenderdash logs
^^^^^^^^^^^^^^^

**Enable file logging**

Use ``dashmate config set`` to configure a location for storing Tenderdash logs on the host file
system. Replace the example path with one that matches your system:

.. code-block:: shell

   dashmate config set platform.drive.tenderdash.log.path "/home/ubuntu/logs/drive-tenderdash.log"

**Disable file logging**

To disable logging to a file, set the path back to ``null``:

.. code-block:: shell

   dashmate config set platform.drive.tenderdash.log.path null

**Change log level**

Tenderdash logs support several levels of detail. In increasing order of detail they are:
``error``, ``warn``, ``info`` (default), ``debug``, and ``trace``. A logging
specification string can also be provided in the RUST_LOG format for more flexibility. To disable
service logs, set the log level to ``silent``. 

The log level can be changed by using ``dashmate config set`` to update the
``platform.drive.abci.logs.*.level`` value. For example, run these commands to change the log level
to debug on your dashmate node:

.. code-block:: shell

  dashmate config set platform.drive.tenderdash.log.level debug
  dashmate restart --platform

**View log settings**

To view the current Tenderdash log settings, run:

.. code-block:: shell

   dashmate config get platform.drive.tenderdash.log

.. _dashmate-doctor:

Collect logs
------------

Dashmate includes the doctor command to make troubleshooting and log reporting easier. The dashmate
doctor command collects important debugging data about the masternode and creates a compressed report file
that can be sent to the support team if necessary. This report includes:

- **Operating System**: Details about the architecture, CPU, memory, and swap
- **Docker**: Status and logs (exit codes, stdout, stderr) for each service
- **Core RPC**: Essential details like the best ChainLock, quorums, blockchain information, peers, and masternode status
- **Tenderdash RPC**: Status, genesis, network information, ABCI details, and a consensus state dump
- **Metrics**: Tenderdash and Drive metrics (if enabled in the configuration)

To create a report, run ``dashmate doctor`` and select **Yes**::

   dashmate doctor

.. figure:: img/dashmate-doctor-details.png
   :align: center
   :width: 90%

   Run the doctor command

Upon successful completion, the full path to the report archive is displayed.

.. figure:: img/dashmate-doctor-done.png
   :align: center
   :width: 90%

   Doctor output

.. _dashmate-metrics:

Metrics
-------

To provide better network visibility to DCG developers for troubleshooting, volunteers can
contribute metrics to the DCG metrics server.

1. Enable metrics on your dashmate node

   .. code-block:: shell

      dashmate config set platform.gateway.metrics.enabled true
      dashmate config set platform.gateway.metrics.host 0.0.0.0
      dashmate config set platform.gateway.metrics.port 9090
      dashmate config set platform.gateway.admin.enabled true

      dashmate config set platform.gateway.rateLimiter.metrics.enabled true
      dashmate config set platform.gateway.rateLimiter.metrics.host 0.0.0.0
      dashmate config set platform.gateway.rateLimiter.metrics.port 9102

      dashmate config set platform.drive.abci.metrics.enabled true
      dashmate config set platform.drive.abci.metrics.host 0.0.0.0
      dashmate config set platform.drive.abci.metrics.port 29090

      dashmate config set platform.dapi.rsDapi.metrics.enabled true
      dashmate config set platform.dapi.rsDapi.metrics.host 0.0.0.0
      dashmate config set platform.dapi.rsDapi.metrics.port 9091      

      dashmate config set platform.drive.tenderdash.metrics.enabled true
      dashmate config set platform.drive.tenderdash.metrics.host 0.0.0.0
      dashmate config set platform.drive.tenderdash.metrics.port 26660

      dashmate restart --platform 

2. Grant access to metrics from the DCG metrics server (34.219.3.238) by updating your network
   configuration (i.e., your firewall, AWS security groups, etc.)

3. Provide DCG with your IP address and port so it can be added to the DCG Prometheus server

Additional Information
======================

For further documentation see the `dashmate repository
<https://github.com/dashpay/platform/blob/master/packages/dashmate/README.md>`__.
