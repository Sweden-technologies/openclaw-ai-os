"""
Hermes Gateway Hook: Discord Channel → Profile Router

Intercepts incoming Discord messages and dispatches them to the correct
Hermes profile based on channel ID. Mirrors the OpenClaw bindings exactly.

Install:
  1. Copy this file to ~/.hermes/hooks/discord_router.py
  2. Add to ~/.hermes/config.yaml:
       hooks:
         on_message: ~/.hermes/hooks/discord_router.py
  3. Restart gateway: hermes gateway restart

Data source: /data/.openclaw/openclaw.json → bindings[]
Generated: 2026-05-11 by OpenClaw AI OS
"""

CHANNEL_PROFILE_MAP = {
    "1496829046795800648": "ashwin_workspace",
    "1496829129918513213": "chris_workspace",
    "1496829323334910123": "neel_workspace",
    "1496829197568446596": "shreyansh_workspace",
    "1496829414871273582": "kristi_workspace",
    "1496829365265371197": "sagar_workspace",
    "1496883525469737031": "shivakumar_workspace",
    "1496827601757409343": "communal_workspace",
    "1496924413998796800": "chris_workspace",
    "1496966258694946816": "chris_workspace",
    "1496966315737485492": "chris_workspace",
    "1497181562008113203": "raghu_workspace",
    "1497229787847069858": "pawan_workspace",
    "1497240405341638756": "apurva_workspace",
    "1497240978510057592": "akash_workspace",
    "1497246029169426442": "anupam_workspace",
    "1497241530665275565": "dipak_workspace",
    "1497241744729837578": "gopika_workspace",
    "1497242170598621255": "manju_workspace",
    "1497243868486303864": "nav_workspace",
    "1497244187500740628": "nidhi_workspace",
    "1497244603059802214": "omkar_workspace",
    "1497244917510963341": "akshay_workspace",
    "1497245238874341386": "arvind_workspace",
    "1497245456814571701": "dhananjay_workspace",
    "1497245919589044345": "pramod_workspace",
    "1497246423346057296": "prasad_workspace",
    "1497246661012095106": "rahul_workspace",
    "1497247001190863109": "sagarkarpe_workspace",
    "149724723995964506": "swapnil_workspace",
    "1497248183489663067": "vignesh_workspace",
    "1497247870242390126": "varsha_workspace",
    "1497248375110635641": "will_workspace",
    "1497248550621544448": "nidhin_workspace",
    "1497248665184764143": "naveen_workspace",
    "1497300077964824870": "chris_workspace",
    "1498694210268954715": "rohit_workspace",
    "1498983121822154762": "rohit_workspace",
    "1497316089724670012": "ethan_workspace",
    "1499715731812515871": "jatin_workspace",
    "1499784067535868470": "pooja_workspace",
    "1499785869782028470": "kailash_workspace",
    "1499816779772592301": "abhishek_workspace",
    "1499832076889882634": "shobha_workspace",
    "1501957923570712786": "masum_workspace",
}

# Discord guild ID for Livio
GUILD_ID = "1496827600302112898"


def on_message(message):
    """
    Called by Hermes gateway for every incoming Discord message.
    Returns the profile name to route to, or None to let default handling proceed.
    """
    channel_id = str(getattr(message, "channel_id", "") or "")
    if not channel_id:
        return None

    profile = CHANNEL_PROFILE_MAP.get(channel_id)
    if profile:
        return {"profile": profile}

    # If channel not in map, fall through to default profile
    return None


def on_gateway_init(gateway):
    """Called once when gateway starts. Good place for logging."""
    gateway.log(f"[discord_router] Loaded {len(CHANNEL_PROFILE_MAP)} channel→profile bindings")
    gateway.log(f"[discord_router] Guild: {GUILD_ID}")


# Self-test
if __name__ == "__main__":
    print(f"Loaded {len(CHANNEL_PROFILE_MAP)} channel→profile bindings")
    print(f"Guild: {GUILD_ID}")
    print(f"Profiles covered: {len(set(CHANNEL_PROFILE_MAP.values()))}")
    # Find duplicates (multiple channels → same profile)
    from collections import Counter
    profile_counts = Counter(CHANNEL_PROFILE_MAP.values())
    dups = {k: v for k, v in profile_counts.items() if v > 1}
    if dups:
        print(f"Multi-channel profiles: {dups}")
