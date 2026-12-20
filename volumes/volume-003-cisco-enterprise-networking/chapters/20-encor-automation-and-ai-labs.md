# Chapter 20: ENCOR Labs — Automation and AI

## Learning Objectives

- Read and write a Python script that calls a REST API and works with the JSON it returns.
- Construct valid JSON-encoded data, and find the fault in invalid JSON.
- Read a YANG module, and map it to the data that NETCONF and RESTCONF return.
- Describe the APIs of Catalyst Center and SD-WAN Manager.
- Interpret the response codes and results of REST API calls.
- Construct an EEM applet that automates a configuration, a troubleshooting step, or data
  collection.
- Compare agent-based and agentless orchestration tools.

## Theory and Architecture

Domain 6.0 of the 350-401 ENCOR v1.2 exam topics, *Automation and AI*, is 15 percent of
the exam. It has seven objectives. This chapter combines the first two, Python and JSON,
in one lab, because the script reads the JSON; every other objective has a lab of its own.
The domain's name includes AI, but none of its seven objectives does, so this chapter has
no AI lab; Labs 14.1 (agentic AI) and 14.2 (prompts) of Chapter 14 cover AI for the CCNA.
All labs run on the lab of [Chapter 999](999-ccna-lab-infrastructure.md) and start from
its baseline.

### Objectives and labs

| Lab | Objective | Kind |
| --- | --- | --- |
| 20.1 | 6.1 Interpret basic Python components and scripts; 6.2 Construct valid JSON-encoded files | Configure and troubleshoot |
| 20.2 | 6.3 Describe the high-level principles and benefits of a data modeling language, such as YANG | Observe |
| 20.3 | 6.4 Describe APIs for Catalyst Center and SD-WAN Manager | Paper |
| 20.4 | 6.5 Interpret REST API response codes and results in payload using Catalyst Center and RESTCONF | Observe and troubleshoot |
| 20.5 | 6.6 Construct an EEM applet to automate configuration, troubleshooting, or data collection | Configure and troubleshoot |
| 20.6 | 6.7 Compare agent vs. agentless orchestration tools, such as Chef, Puppet, Ansible, and SaltStack | Observe, and a paper part |

The kinds are those of Chapter 15. A **configure** lab sets something up, proves it with a
positive test, and breaks it on purpose in a negative test, undoing each fault before the
next. An **observe** lab builds a known state and reads it. A **paper** lab answers from
documentation what the lab cannot run.

### How this chapter uses the earlier labs

Lab 18.6 turned on NETCONF and RESTCONF on r1 and read them with `ssh` and `curl`. Lab 14.5
ran commands with Ansible from `admin-201`. The labs of this chapter reuse both: Labs 20.1,
20.2, and 20.4 enter Lab 18.6 step 1 and talk to r1 from a script, and Lab 20.6 runs the
Ansible project of Block J (Chapter 14) again to compare it with tools that need an agent.

### Where the labs run

- **Labs 20.1, 20.2, and 20.4** run on r1 and `admin-201`. Lab 20.5 uses r1 and r2, and
  Lab 20.6 all five network devices, as Lab 14.5 does. They fit on CML-Free with the core
  topology.
- **`admin-201`** runs Ubuntu 24.04 (Volume CCI). Lab 20.1 needs `python3` and the package
  `python3-requests`; Lab 20.2 can use `pyang`, if the distribution packages it.
- **The paper labs** (20.3, and the paper part of 20.6) need no device. Cisco's DevNet
  sandboxes offer Catalyst Center and SD-WAN Manager to try the calls, but they are outside
  this lab, and this chapter does not depend on them.
- **On Packet Tracer,** Lab 20.5 may run if Packet Tracer accepts `event manager`; record
  what it accepts. The other configure labs cannot run, because Packet Tracer has no
  NETCONF or RESTCONF and no link to `admin-201`.

### Shared prerequisites

- Each lab starts from the baseline of Chapter 999 (Lab 999.3), and its Return to baseline
  step puts the lab back there (Lab 999.4).
- Lab 999.2's record of the image: Labs 20.1, 20.2, and 20.4 need r1 to accept NETCONF and
  RESTCONF, and Lab 20.5 needs EEM applets (Lab 999.2 step 5). If the image rejects
  `event manager applet`, run Lab 20.5 on Cat8000v for r1, or read it as a paper lab, and
  record which you did.
- **Keep the console.** Lab 18.6 step 1 adds `aaa new-model`, which makes r1's console ask
  for a username; log in there as `<ADMIN>`.
- **No password in a file or on a command line.** The scripts ask for the password with
  `getpass`, and `curl -u '<ADMIN>'` prompts for it, as in Lab 18.6.

## Design Considerations

- **Python for the network engineer.** A script needs a few parts: imports, variables,
  data types (string, integer, boolean, list, dictionary), loops, conditions, functions,
  and error handling with `try` and `except`. The `requests` library sends HTTP requests;
  `json` turns JSON text into dictionaries and lists, and back.
- **JSON is strict.** Keys are strings in double quotes; values are strings, numbers,
  `true`, `false`, `null`, objects, or arrays; items are separated by commas with none after
  the last. Single quotes, a trailing comma, or a comment make a file invalid.
- **YANG describes the data, not the transport.** A module defines containers, lists with
  keys, and typed leaves. NETCONF carries the data as XML, RESTCONF as XML or JSON, and the
  same module decides what is valid in each. A client that knows the module knows what the
  device will accept before it sends anything.
- **Controller APIs.** Catalyst Center and SD-WAN Manager each offer a northbound REST API
  for intent (sites, devices, templates, policies) and send events to other systems. A
  client authenticates once (Catalyst Center: a token in `X-Auth-Token`; SD-WAN Manager: a
  session cookie, plus an XSRF token for changes), then sends those credentials with each
  request.
- **Response codes come in classes.** 2xx means success (`200` OK, `201` Created, `204` No
  Content), 4xx a fault of the client (`400` Bad Request, `401` Unauthorized, `403`
  Forbidden, `404` Not Found, `405` Method Not Allowed, `406` Not Acceptable, `409`
  Conflict), and 5xx a fault of the server. Read the body too: RESTCONF and Catalyst Center
  explain an error in the payload.
- **EEM runs on the device.** An applet pairs one event (a syslog pattern, a timer, an SNMP
  value, a manual run) with numbered actions (a CLI command, a syslog message, a mail). It
  acts within a second, with no server, but it is configured per device and is hard to test.
  The actions run in the order of their labels sorted as text, not as numbers, so `10.0`
  runs before `2.0`; number them `1.0` to `9.0`, or with equal widths such as `010`.
- **Agent or agentless.** Puppet and Chef install an agent on each node that pulls its
  configuration from a server; SaltStack usually runs a minion agent and can also work over
  SSH; Ansible pushes over SSH or an API and needs no agent. Network devices rarely run
  agents, which is why agentless tools lead in networking.

## Implementation and Automation

Each lab lists its commands in the order to enter them, with the addresses of Chapter 999
and IOL interface names; translate them with the interface map of Lab 999.2. The scripts go
in `~/encor-py/` on `admin-201`. This chapter adds one address, `172.16.98.20/32`, on r1's
`Loopback20` in Lab 20.4. It lies in `172.16.98.0/24`, where Lab 13.1 puts a test loopback
on sw1 (`172.16.98.1`), and nothing else uses it; Lab 999.4 removes it.

## Validation and Troubleshooting

| Symptom | Likely cause | Check |
| --- | --- | --- |
| `ModuleNotFoundError: No module named 'requests'` | The package is not installed | `sudo apt install python3-requests` |
| `requests.exceptions.SSLError` | The certificate of r1 is self-signed | `verify=False`, the Python form of `curl -k` (Lab 19.5), for the lab only |
| `KeyError` in a script | The JSON has a different key than the script expects, often a module prefix | Print the keys with `print(data.keys())` |
| `json.decoder.JSONDecodeError` | The text is not valid JSON (single quotes, a trailing comma) | `python3 -m json.tool <FILE>` names the line and column |
| `409` on a `POST` | The resource already exists | Use `PATCH` or `PUT`, or `DELETE` it first |
| `400` with an `invalid-value` or `missing-element` error | The body breaks the YANG model (a wrong type, or a missing key) | Read the module with `get-schema` or `pyang` |
| An EEM applet never runs | The pattern does not match the log text, or the applet is not registered | `show event manager policy registered`, `show event manager history events` |
| An EEM `cli` action fails | The applet did not enter `enable` first, or AAA needs a user for EEM | `debug event manager action cli`, `event manager session cli username` |

## Security and Best Practices

- Never write a password into a script or a file; ask with `getpass`, or read it from a
  vault or an environment variable set without writing the password into the shell history.
- Verify the certificate of every API outside a lab; `verify=False` hides an impostor.
- Give scripts and orchestration tools an account of their own, with the lowest level that
  does the job, so that the logs tell a script from a person.
- Test an EEM applet that changes the configuration on a lab device first, and give it a
  guard that stops it from looping.
- Keep playbooks, scripts, and applets in version control, and review changes as code.

## References and Knowledge Checks

**References:**

- Cisco, [350-401 ENCOR v1.2 exam
  topics](https://learningnetwork.cisco.com/s/encor-exam-topics).
- [Chapter 08](08-ios-xe-programmability-and-network-automation.md) for programmability,
  YANG, and EEM, [Chapter 09](09-catalyst-center-sd-access-assurance-and-operations.md) for
  Catalyst Center, and [Chapter 04](04-enterprise-wan-internet-edge-and-catalyst-sd-wan.md)
  for SD-WAN Manager.
- RFC 8040 (RESTCONF), RFC 6241 (NETCONF), RFC 7950 (YANG 1.1), RFC 8259 (JSON).
- Chapter 14 (Lab 14.5, Ansible), Chapter 18 (Lab 18.6, NETCONF and RESTCONF), and
  [Chapter 999](999-ccna-lab-infrastructure.md), the lab.

**Knowledge checks:**

1. In the script of Lab 20.1, which line turns the response into Python data, and what type
   is `data["ietf-interfaces:interfaces"]["interface"]`?
2. Why does `intf.get("description", "")` not fail where `intf["description"]` can?
3. Name three faults that make a JSON file invalid.
4. In a YANG module, what is the difference between a container, a list, and a leaf, and
   what does the key of a list do?
5. Why can the same YANG module serve NETCONF and RESTCONF?
6. How does a client of the Catalyst Center API get a token, and where does it send it?
7. How does a client of SD-WAN Manager authenticate, and what does it send with each
   request after that?
8. What do `200`, `201`, `204`, `400`, `401`, `404`, `406`, and `409` mean?
9. Why does a second `POST` of the same loopback return `409`, and what would `PATCH` do?
10. Which parts does an EEM applet have, and in which order do its actions run?
11. Why does the applet of Lab 20.5 enter `enable` before `configure terminal`?
12. How can an EEM applet that changes the configuration loop, and how do you prevent it?
13. Which of Chef, Puppet, Ansible, and SaltStack need an agent on the node, and which push
    and which pull?
14. Why are agentless tools common for network devices?

## Hands-On Lab

### Lab 20.1 — Python and JSON against RESTCONF

**Goal.** Read r1's interfaces with a Python script, write the result as a JSON file,
validate JSON by hand, and read the errors that a script and a JSON parser give.

| Objective | Topic |
| --- | --- |
| 6.1 | Interpret basic Python components and scripts |
| 6.2 | Construct valid JSON-encoded files |

**Uses.** r1 and `admin-201`, from the baseline, and r1's console, which stays open.

**Configure.**

1. On r1, Lab 18.6 step 1 (AAA, the HTTPS server, NETCONF, and RESTCONF).
2. On `admin-201`: `sudo apt install python3-requests`, then
   `mkdir -p ~/encor-py && cd ~/encor-py`.
3. Write `get_intf.py`:

   ```python
   import getpass
   import json

   import requests
   import urllib3

   urllib3.disable_warnings()  # lab only: r1's certificate is self-signed

   HOST = "10.200.0.76"
   URL = f"https://{HOST}/restconf/data/ietf-interfaces:interfaces"
   HEADERS = {"Accept": "application/yang-data+json"}


   def main():
       user = input("User: ")
       password = getpass.getpass()
       r = requests.get(URL, auth=(user, password), headers=HEADERS,
                        verify=False, timeout=10)
       print("Status:", r.status_code)
       r.raise_for_status()
       data = r.json()
       interfaces = data["ietf-interfaces:interfaces"]["interface"]
       for intf in interfaces:
           print(intf["name"], intf.get("enabled"), intf.get("description", ""))
       with open("interfaces.json", "w") as f:
           json.dump(data, f, indent=2)


   if __name__ == "__main__":
       main()
   ```

   Read it before you run it: the imports, the constants, a function, a dictionary of
   headers, the call, the conversion from JSON (`r.json()`), the loop over a list, and the
   file written with `json.dump`.

**Positive test.**

1. `python3 get_intf.py`, as `<ADMIN>`: `Status: 200`, then one line per interface, with
   `True` or `False`, and the description where there is one. If the list is empty, the
   image does not map its interfaces to `ietf-interfaces` (Lab 18.6): record it.
2. `python3 -m json.tool interfaces.json | head -20` prints the file; name an object, an
   array, a string, and a boolean in it.
3. **Construct JSON.** Write `loopback.json` by hand, the body that Lab 20.4 will send:

   ```json
   {
     "Cisco-IOS-XE-native:Loopback": [
       {
         "name": 20,
         "ip": {
           "address": {
             "primary": {"address": "172.16.98.20", "mask": "255.255.255.255"}
           }
         }
       }
     ]
   }
   ```

   `python3 -m json.tool loopback.json` prints it back: it is valid.

**Negative test.** Undo each fault before the next.

1. **A wrong key.** In the script, change `"interface"` to `"interfaces"`. The run stops
   with `KeyError: 'interfaces'`, after `Status: 200`: the request worked, the code that
   reads it did not. Put it back. `intf.get("description", "")` never fails this way: `get`
   returns its default when the key is missing, which is why the script uses it for the
   leaves that an interface may lack.
2. **A wrong password.** Run it with a wrong password: `Status: 401`, then
   `requests.exceptions.HTTPError` from `raise_for_status()`.
3. **Invalid JSON.** Make three copies of `loopback.json`, and break each one way: single
   quotes around a key, a comma after the last item of an object, and `True` in place of a
   number. `python3 -m json.tool` names the line and column of each fault; record the
   messages. (`True` is Python, not JSON; JSON writes `true`.)
4. **No timeout.** Make r1 drop the requests silently. From the console:

   ```text
   ip access-list extended DROP-HTTPS
    10 deny tcp host 10.200.0.74 any eq 443
    20 permit ip any any
   interface Ethernet0/0
    no ip unreachables
    ip access-group DROP-HTTPS in
   ```

   `no ip unreachables` stops r1 from answering the denied packets, so the client hears
   nothing; SSH and everything else still pass. Remove `timeout=10` and run the script: it
   waits about two minutes, the SYN retries of Linux by default, before it fails. Put the
   timeout back and run it again: it fails after 10 seconds with
   `requests.exceptions.ConnectTimeout`. Remove the access group and the ACL, and enter
   `ip unreachables`. (Shutting `Ethernet0/0` instead does not show this: `admin-201`
   shares the subnet, its ARP requests go unanswered, and both runs fail in about 3
   seconds with `No route to host`.)

**Evidence.** The script, its output, `interfaces.json`, `loopback.json`, and the error of
each fault.

**Return to baseline.** Lab 999.4. Keep `~/encor-py/` for Lab 20.4.

### Lab 20.2 — YANG: read a module and map it to the data

**Goal.** Fetch the module `ietf-interfaces` from r1, read its structure, and match each
part of the JSON of Lab 20.1 to the statement that defines it.

| Objective | Topic |
| --- | --- |
| 6.3 | Describe the high-level principles and benefits of a data modeling language, such as YANG |

**Uses.** r1 and `admin-201`, from the baseline, and r1's console, which stays open.

**Configure.** On r1, Lab 18.6 step 1.

**Positive test.**

1. **List the modules.** From `admin-201`:

   ```text
   curl -sk -u '<ADMIN>' -H 'Accept: application/yang-data+json' https://10.200.0.76/restconf/data/ietf-yang-library:modules-state | python3 -m json.tool | grep -A4 '"name": "ietf-interfaces"'
   ```

   Record the revision of `ietf-interfaces`; if it is not in the lines shown, widen `-A`.
   If the image answers `404`, it uses the newer library: read
   `ietf-yang-library:yang-library` the same way.
2. **Fetch the module with NETCONF.** Open `ssh -p 830 <ADMIN>@10.200.0.76 -s netconf`, and
   paste the hello of Lab 18.6, then:

   ```xml
   <rpc message-id="3" xmlns="urn:ietf:params:xml:ns:netconf:base:1.0"><get-schema xmlns="urn:ietf:params:xml:ns:yang:ietf-netconf-monitoring"><identifier>ietf-interfaces</identifier><format>yang</format></get-schema></rpc>]]>]]>
   ```

   The reply carries the module as text. Copy it into `~/encor-py/ietf-interfaces.yang`
   (from `module` to the last `}`, with the XML entities `&lt;`, `&gt;`, `&amp;`, and
   `&quot;`, if any, turned back into `<`, `>`, `&`, and `"`), then close the session with
   message 2 of Lab 18.6.
3. **Read it.** In the module, find `container interfaces`, `list interface` with
   `key "name"`, `leaf name` (type `string`), `leaf description`, `leaf enabled` (type
   `boolean`, `default "true"`), and `leaf type` (an `identityref`, mandatory). If `pyang`
   is installed, `pyang -f tree ietf-interfaces.yang` draws the same structure. Write a
   table that maps each key of `interfaces.json` from Lab 20.1 to its statement.

**Negative test.**

1. **A module the device does not have.** Repeat the `get-schema` with the identifier
   `ietf-nothing`: the reply is an `rpc-error`; record its `error-tag`.
2. **A value of the wrong type.** Send the `PATCH` of Lab 18.6 step 3 with
   `"enabled": "yes"` in place of the description. RESTCONF rejects it with `400` and an
   error that names the value: the module allows only `true` or `false`. Record the body.
   On an image that uses the native fallback of Lab 18.6, which has no `enabled`, send
   `"mtu": "abc"`, a string for a number leaf, and record the error.

**Evidence.** The library entry, the module, the mapping table, and the two errors.

**Return to baseline.** Lab 999.4.

### Lab 20.3 — The Catalyst Center and SD-WAN Manager APIs on paper

**Goal.** Describe how a client authenticates to each controller, what it can ask for, and
how each API reports its result.

| Objective | Topic |
| --- | --- |
| 6.4 | Describe APIs for Catalyst Center and SD-WAN Manager |

**Uses.** No device. The API references of Catalyst Center (Intent API) and SD-WAN Manager,
and [Chapter 09](09-catalyst-center-sd-access-assurance-and-operations.md) and
[Chapter 04](04-enterprise-wan-internet-edge-and-catalyst-sd-wan.md).

**Configure.** From the references, write down for each controller:

- **Authentication.** Catalyst Center: `POST /dna/system/api/v1/auth/token` with HTTP
  Basic, which returns a token; later requests send it in `X-Auth-Token`. SD-WAN Manager:
  a form `POST` to `/j_security_check` that returns a session cookie (`JSESSIONID`), then
  `GET /dataservice/client/token` for a cross-site request forgery token, sent in
  `X-XSRF-TOKEN` with each request that changes something. Record what your release
  documents, since the newer releases of SD-WAN Manager also accept a bearer token.
- **Inventory.** The call that lists the devices: `GET /dna/intent/api/v1/network-device`,
  and `GET /dataservice/device`.
- **Asynchronous tasks.** Catalyst Center answers many changes with `202 Accepted` and a
  task ID; the client polls `GET /dna/intent/api/v1/task/<TASK_ID>` until it ends.
- **Events.** Both can send events to a webhook or a syslog server instead of being polled.

**Positive test.** Draw the sequence for each: authenticate, list devices, change something,
read the result. Mark where the token goes and which code each step should return.

**Negative test.** For each, write what the client sees when the token is missing or
expired, and what it should do.

**Evidence.** The two sequences and the notes.

**Return to baseline.** Nothing to undo.

### Lab 20.4 — REST API response codes and payloads

**Goal.** Make RESTCONF return each common code on purpose, and read the payload of each.

| Objective | Topic |
| --- | --- |
| 6.5 | Interpret REST API response codes and results in payload using Catalyst Center and RESTCONF |

**Uses.** r1 and `admin-201`, from the baseline, `loopback.json` from Lab 20.1, and r1's
console, which stays open.

**Configure.** On r1, Lab 18.6 step 1. On `admin-201`, `cd ~/encor-py` and set the common
part of each command once. They last as long as the shell: in a new shell, `cd ~/encor-py`
and set them again.

```text
U=https://10.200.0.76/restconf/data
J='application/yang-data+json'
```

**Positive test.** Run each, enter the password, and record the code and the body:

1. **200.**
   `curl -sk -u '<ADMIN>' -H "Accept: $J" -w '\n%{http_code}\n' $U/Cisco-IOS-XE-native:native/hostname`
2. **201.** Create the loopback:

   ```text
   curl -sk -u '<ADMIN>' -X POST -H "Content-Type: $J" -H "Accept: $J" -w '\n%{http_code}\n' -d @loopback.json $U/Cisco-IOS-XE-native:native/interface
   ```

   The code is `201` (Created), with no body. `show ip interface brief` on r1 lists
   `Loopback20` with `172.16.98.20`.
3. **204.** Add a description with `PATCH`, the body
   `{"Cisco-IOS-XE-native:Loopback":[{"name":20,"description":"set by RESTCONF"}]}`, to
   `$U/Cisco-IOS-XE-native:native/interface/Loopback=20`: `204` (No Content).
4. **204 again.** `DELETE` the same URL: `204`, and `Loopback20` is gone.

**Negative test.** Record the code and the `errors` object of each.

1. **409.** `POST` the loopback twice: the second returns `409` and the error tag
   `data-exists`. A `PATCH` with the same body would merge into the existing loopback and
   return `204` instead. `DELETE` it afterward.
2. **404.** `GET $U/Cisco-IOS-XE-native:native/interface/Loopback=20` after the delete:
   `404`.
3. **400.** `POST` a copy of `loopback.json` with a trailing comma: `400`, with an error
   such as `malformed-message`.
4. **401 and 406.** A wrong password, and `-H 'Accept: text/plain'`, as in Lab 18.6.
5. **405.** `POST` to `$U/Cisco-IOS-XE-native:native/hostname`, a leaf that cannot have
   children. Record the code: `405` (Method Not Allowed) or `400`, as the image decides.

**Paper part.** From the Catalyst Center API reference: what does `202` with an
`executionStatusUrl` or a `taskId` mean, what does the client do next, and in which field
of the task does it find whether the change failed?

**Evidence.** The code and body of each request, and the answers of the paper part.

**Return to baseline.** Lab 999.4.

### Lab 20.5 — EEM applets

**Goal.** Write one applet that repairs a configuration change and one that collects data on
demand, and find why an applet does not run.

| Objective | Topic |
| --- | --- |
| 6.6 | Construct an EEM applet to automate configuration, troubleshooting, or data collection |

**Uses.** r1 and r2, from the baseline, and r1's console. The baseline has no
`aaa new-model`, so the `cli` actions need no user.

**Configure.** On r1:

1. **Configuration: undo a shutdown of the link to r2.**

   ```text
   event manager applet E01-NOSHUT
    event syslog pattern "Interface Ethernet0/1, changed state to administratively down"
    action 1.0 syslog priority warnings msg "EEM: Ethernet0/1 was shut; restoring it"
    action 2.0 cli command "enable"
    action 3.0 cli command "configure terminal"
    action 4.0 cli command "interface Ethernet0/1"
    action 5.0 cli command "no shutdown"
    action 6.0 cli command "end"
   ```

2. **Data collection on demand.** `<FS>` is the default file system of r1, which
   `show file systems` marks with `*`: `flash` or, on some IOL images, `unix`. Record
   which.

   ```text
   event manager applet COLLECT
    event none
    action 1.0 cli command "enable"
    action 2.0 cli command "show ip interface brief | append <FS>:eem-collect.txt"
    action 3.0 cli command "show clock | append <FS>:eem-collect.txt"
    action 4.0 syslog msg "EEM: data collected to <FS>:eem-collect.txt"
   ```

3. Read `show event manager policy registered`.

**Positive test.**

1. From the console, `configure terminal`, `interface Ethernet0/1`, `shutdown`, `end`.
   Within a few seconds, r1 logs the EEM message, then the interface comes up again.
   `show event manager history events` lists the run.
2. `event manager run COLLECT`, then `more <FS>:eem-collect.txt`: the two outputs.

**Negative test.** Undo each fault before the next.

1. **A pattern that does not match.** Change the pattern to `"Ethernet0/1 down"` (remove
   the applet and enter it again with the new event line). Shut `Ethernet0/1`: nothing
   happens; the history has no run. Put the pattern back and `no shutdown` the interface.
2. **No `enable`.** Enter `event manager applet E01-NOSHUT` and `no action 2.0`. Shut the
   interface: the applet runs, but the interface stays down. Turn on
   `debug event manager action cli`, shut it again, and read why: the commands ran in user
   EXEC, where `configure terminal` does not exist. `undebug all`, put the action back,
   and `no shutdown`.
3. **A loop.** Think before you try: an applet whose action produces the log line that
   triggers it runs again and again. Write down how `ratelimit <SECONDS>` on the event
   (`event syslog pattern "..." ratelimit 60`), or a pattern that the applet's own output
   cannot match, prevents it; `maxrun` limits how long one run lasts, so it does not stop
   a chain of short runs. Do not build one.

**Evidence.** The applets, the log of each run, the history, the file, and the results of
the faults.

**Return to baseline.** `delete <FS>:eem-collect.txt`, then Lab 999.4.

### Lab 20.6 — Agent and agentless orchestration

**Goal.** Run the agentless tool of Lab 14.5 again, show that the devices run nothing for
it, and compare it with the tools that need an agent.

| Objective | Topic |
| --- | --- |
| 6.7 | Compare agent vs. agentless orchestration tools, such as Chef, Puppet, Ansible, and SaltStack |

**Uses.** All five network devices and `admin-201`, from the baseline, and Block J of
Chapter 14.

**Configure.** On r1, `login on-success log`, so that each login writes a log line.
Apply Block J if the project is not there, and run the playbook `collect.yml` of Lab 14.5
step 3.

**Positive test.**

1. The playbook collects from all five devices. The run takes seconds, so run `show users`
   on r1 repeatedly during it to catch the SSH session from `10.200.0.74`, or read the
   login line in `show logging`. After the run, r1 has no
   process or account of Ansible left. Record what reached r1: SSH and the user `<ADMIN>`.
   The log shows the login, not the `show` commands; seeing those would need AAA command
   accounting (Lab 19.2).
2. On `admin-201`, `ansible --version` names the control node's Python and collection path:
   all the logic is there.

**Negative test.** Stop SSH on r1 (`line vty 0 15`, `transport input none`, from the
console), and run the playbook: r1 fails with a connection error, and the other four
succeed. An agentless tool can only reach what its transport reaches. Put
`transport input ssh` back.

**Paper part.** Fill in a table for Chef, Puppet, Ansible, and SaltStack: agent or not,
push or pull, language of the configuration (Ruby recipes, the Puppet language, YAML, YAML
with Jinja), the transport, and how each reaches a network device that cannot run an agent
(for example, a proxy agent or an SSH mode). Say which you would choose for this lab, and
why.

**Evidence.** The playbook output, `show users` or the login line, the fault, and the table.

**Return to baseline.** Lab 999.4.

## Lab Verification

Each lab is complete when its positive test passed, each fault of its negative test showed
the result written there or a result that you recorded and explained, its evidence is in
`evidence/<lab>/<date>/` on `admin-201`, and the devices are back at the baseline.

- **Lab verified by:** *pending*
- **Date:** *pending*

## Summary and Completion Checklist

- [ ] Lab 20.1: the script reads r1's interfaces and writes JSON, a JSON file built by hand,
  and the error of each fault.
- [ ] Lab 20.2: the module fetched, read, and mapped to the data.
- [ ] Lab 20.3: the sequences of both controller APIs.
- [ ] Lab 20.4: each code made on purpose, with its body.
- [ ] Lab 20.5: an applet that repairs a change, one that collects data, and why each fault
  stopped them.
- [ ] Lab 20.6: the agentless run, its fault, and the comparison table.
