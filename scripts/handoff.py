"""Ensemble audio 1. Run from dispatch.sh with the video project's Python."""
from functools import lru_cache
import hashlib
import json
import os
from pathlib import Path
import re
import secrets
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import tomllib


MARK = "Ensemble audio 1"
BASE = Path(__file__).absolute().parent.parent
PROJECT = Path.cwd()
WORKSHOP = [sys.executable, "-B", "workshop/workshop.py", "audio"]


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def local(path):
    require(not path.is_symlink() and path.resolve() == path.absolute(), f"Linked path: {path}")
    return path


def read(path):
    require(local(path).is_file(), f"Missing file: {path}")
    return path.read_text(encoding="utf-8")


def load(path):
    data = json.loads(read(path))
    require(isinstance(data, dict), f"Expected object in {path}")
    return data


def stamp(path):
    s = path.stat()
    return s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns


@lru_cache(maxsize=512)
def _hash(path, before):
    with path.open("rb") as stream:
        value = hashlib.file_digest(stream, "sha256").hexdigest()
    require(stamp(path) == before, f"Changed while reading: {path}")
    return value


def sha(path):
    require(local(path).is_file(), f"Missing file: {path}")
    return _hash(path, stamp(path))


def workshop_files(folder):
    """Pin workshop code, templates and settings, without walking build or media caches."""
    for path in local(folder).iterdir():
        if path.name in {"__pycache__", "node_modules", "build", "dist", "cache"} or path.name.startswith("."):
            continue
        if path.is_dir():
            yield from workshop_files(path)
        elif path.suffix.lower() in {
            ".py", ".h", ".c", ".cpp", ".hpp", ".m", ".mm", ".swift", ".sh",
            ".js", ".cjs", ".mjs", ".jsx", ".ts", ".tsx", ".css", ".html", ".svg",
            ".json", ".yaml", ".yml", ".toml", ".md", ".glsl", ".metal",
        }:
            yield path


def identity():
    def digest(root, files):
        entries = [(str(p.relative_to(root)), sha(p)) for p in sorted(files)]
        return hashlib.sha256(json.dumps(entries).encode()).hexdigest()

    skill = read(BASE / "SKILL.md")
    version, = re.findall(r'^  version: "([^"]+)"$', skill, re.M)
    files = [BASE / name for name in ("SKILL.md", "scripts/dispatch.sh", "scripts/handoff.py")]
    files += list((BASE / "references").glob("*.md"))
    me = tomllib.loads(read(PROJECT / "pyproject.toml"))["project"]["version"]
    project_files = [PROJECT / name for name in ("pyproject.toml", "uv.lock", "AGENTS.md")]
    project_files.extend(workshop_files(PROJECT / "workshop"))
    guide = read(PROJECT / "workshop/README.md")
    for text in (skill, guide):
        require("Ensemble format 2" in text and MARK in text, "Need Ensemble format 2 and Ensemble audio 1")
    return [MARK, f"Flow: {version} {BASE} sha256={digest(BASE, files)}",
            f"Me: {me} {PROJECT} sha256={digest(PROJECT, project_files)}"]


def create(path, text):
    """Install one complete, immutable record without replacing an earlier one."""
    with TemporaryDirectory(dir=path.parent) as temp:
        new = Path(temp) / path.name
        new.write_text(text, encoding="utf-8")
        os.link(new, path)


def audio(action, root, *args):
    result = subprocess.run([*WORKSHOP, action, root, *args], stdout=subprocess.PIPE, text=True)
    if result.returncode:
        raise SystemExit(result.stdout.strip() or f"audio {action} failed")
    require(json.loads(result.stdout).get("status") == "ready", f"audio {action} did not return ready")


def field(lines, name):
    values = [line.removeprefix(name + ": ") for line in lines if line.startswith(name + ": ")]
    require(len(values) == 1 and values[0], f"Missing or conflicting {name}")
    return values[0]


def saved_packet(directory):
    original = local(directory / "packet.md")
    recovery = local(directory / "recovery-01/packet.md")
    if recovery.parent.exists():
        require(recovery.is_file(), f"Incomplete recovery packet in {directory}")
        if original.exists():
            require(sha(original) == sha(recovery), f"Conflicting recovery packet in {directory}")
        return recovery
    return original


class Run:
    def __init__(self, root, recovering=None):
        if tomllib.loads(read(PROJECT / "pyproject.toml"))["project"].get("name") == "ensemble-me":
            require(BASE == Path.home() / ".agents/skills/ensemble-flow",
                    "Ensemble Me requires the approved account installation for this Run")
        self.root = local(root)
        self.dispatch = local(root / "dispatch")
        self.trial = local(root / "first-song")
        self.film = local(root / "film")
        self.director = local(root / "director.txt")
        self.choice = local(self.trial / "choice.json")
        self.pending = local(self.trial / ".choosing.json")
        self.order = local(self.trial / "order.txt")
        self.key = local(self.trial / "key.txt")
        brief = read(root / "brief.md").splitlines()
        require(MARK in brief, "Missing audio declaration. Resume a verified legacy Run with its original versions.")
        self.pins = identity()
        for pin in self.pins:
            require(brief.count(pin) == 1, f"Missing or changed Run identity: {pin.split(':')[0]}")
            if pin != MARK:
                field(brief, pin.split(":")[0])
        for packet in self.dispatch.rglob("packet.md"):
            require(read(packet).splitlines().count(MARK) == 1, f"Missing or conflicting audio declaration in {packet}")
            if packet.parent.name == "recovery-01":
                saved_packet(packet.parent.parent)
        for receipt in self.dispatch.rglob("receipt.json"):
            if receipt.relative_to(self.dispatch).parts[0] != "retry" and local(receipt).stat().st_size:
                directory = receipt.parent
                if directory.parent == self.dispatch:
                    # Only recover-start may reconstruct a proven unsent, missing original.
                    # dispatch.sh still requires the separate recovery.md evidence.
                    if directory.name == recovering and not (directory / "recovery-01").exists():
                        continue
                    packet = saved_packet(directory)
                else:
                    packet = receipt.with_name("packet.md")
                require(packet.is_file(), f"Missing packet for {receipt}")
        audio("status", root)
        path = local(root / "audio/session.json")
        self.session = load(path) if path.exists() else {}
        self.song = self.session.get("firstSong")
        self.selected = self.session.get("selected")
        self.video = self.session.get("decision", {}).get("video") if self.selected else None
        if self.song:
            require(re.fullmatch(r"S[0-9]{3,}", self.song) and field(brief, "First song") == self.song,
                    "First song and session disagree")
        else:
            require(not any(line.startswith("First song:") for line in brief)
                    and not any(p.exists() for p in (root / "audio", self.trial, self.director, self.film,
                                                     self.dispatch / "director", self.dispatch / "trial-first")),
                    "First song evidence without a session")
        if self.choice.exists():
            choice = load(self.choice)
            order = read(self.key)
            require(order in ("1 a\n2 b\n", "1 b\n2 a\n") and choice["video"] in (1, 2)
                    and order.splitlines()[choice["video"] - 1].split()[1] == choice["folder"]
                    and [choice["director"], choice["folder"]] in [row[1:] for row in self.order_rows()]
                    and choice["song"] == self.song and read(self.director).strip() == choice["director"]
                    and (not self.selected or self.video == choice["video"]), "Conflicting director handoff")

    def complete(self):
        require(self.selected and read(self.director).strip() in ("opus", "astra")
                and local(self.film / self.song / "plan.json").is_file(), "First song decision or director incomplete")
        if self.video == "single":
            require(not self.order.exists() and not self.choice.exists(), "Conflicting director paths")
        else:
            require(self.choice.exists(), "Finish the recorded trial choice first")

    def common(self):
        rev = self.session.get("commonRevision")
        require(rev and re.fullmatch(r"r[0-9]{2,}", rev), "Freeze first-song audio and record commonRevision")
        folder = self.root / "audio/compare" / rev
        common = load(folder / "common.json")
        require(common["song"] == self.song and common["revision"] == rev, "Stale common audio")
        return (f"Common audio: {folder / 'common.m4a'}\nAudio SHA-256: {common['hash']}\n"
                f"Frames: [0, {common['frames']})\nFade (seconds): {json.dumps(common['fade'])}")

    def assignment(self, role, songs, preview, recovering):
        if role in ("ears", "ingest"):
            return "Scope: " + ("map" if role == "ears" else role)
        if role.startswith("audience-"):
            self.complete()
            earlier = list(self.dispatch.glob("audience-*"))
            require(not earlier or (recovering and earlier == [self.dispatch / role]), "Audience already requested")
            return "Scope: film"
        require(not self.selected and not self.choice.exists() and not self.pending.exists(),
                "Use follow with the chosen director")
        common = self.common()
        if role == "director":
            require(not self.order.exists() and not (self.trial / "song.txt").exists(),
                    "A trial is in progress")
            require(songs == self.song, f"Assign only {self.song} before the first decision")
        elif role in ("trial-first", "trial-second"):
            require(not self.director.exists() and not self.film.exists() and not self.key.exists()
                    and read(self.trial / "song.txt").strip() == self.song, "Wrong or closed trial")
            if not self.order.exists():
                require(role == "trial-first" and not recovering and not (self.dispatch / role).exists(),
                        "Missing trial order. Do not redraw.")
                if not preview:
                    names = secrets.choice([("opus", "astra"), ("astra", "opus")])
                    folders = secrets.choice(["ab", "ba"])
                    create(self.order, "".join(f"{turn} {name} {folder}\n" for turn, name, folder
                                               in zip(("first", "second"), names, folders)))
            if self.order.exists():
                self.order_rows()
            if role == "trial-second":
                first = read(saved_packet(self.dispatch / "trial-first"))
                require(common in first, "Both directors need the same frozen audio")
        else:
            raise SystemExit("Unknown role")
        return f"Scope: picture {self.song}\n{common}"

    def order_rows(self):
        rows = [line.split() for line in read(self.order).splitlines()]
        require(len(rows) == 2 and all(len(row) == 3 for row in rows)
                and [row[0] for row in rows] == ["first", "second"]
                and {row[1] for row in rows} == {"opus", "astra"}
                and {row[2] for row in rows} == {"a", "b"}, "Damaged trial order")
        return rows

    def receipts(self):
        for path in self.dispatch.rglob("receipt.json"):
            role = path.relative_to(self.dispatch).parts[0]
            if role == "follow" or not read(path).strip():
                continue
            result = load(path).get("result") or {}
            if result.get("taskId") and result.get("dispatchId"):
                yield role, result["taskId"], result["dispatchId"], path

    def follow(self, packet, target):
        records = list(self.receipts())
        tasks = {task for _, task, dispatch, _ in records if dispatch == target}
        roles = {role for role, task, _, _ in records if task in tasks and role != "retry"}
        require(len(tasks) == len(roles) == 1, "Cannot bind follow target to a unique worker")
        role = roles.pop()
        allowed = {"director"}
        if self.choice.exists():
            folder = load(self.choice)["folder"]
            allowed = {"trial-" + turn for turn, _, f in self.order_rows() if f == folder}
        elif self.order.exists():
            allowed = {"trial-first", "trial-second"}
        text = read(packet)
        require(not any(name in text for name in ("key.json", "order.txt", "key.txt", "publication.json")),
                "Keep comparison records out of worker packets")
        lines = text.splitlines()
        require(lines.count(MARK) == 1, "Include the audio declaration in the follow packet")
        scope = field(lines, "Scope")
        if scope == "map":
            require(role == "ears", "Send map work to ears")
            return
        if self.selected:
            self.complete()
            if scope == "film":
                require(role in allowed or role == "ears", "Wrong whole-film worker")
                return
        match = re.fullmatch(r"(mix|picture) (S[0-9]{3,})", scope)
        require(match, "Use map, mix <song>, picture <song> or film as the follow scope")
        kind, song = match.groups()
        require((role == "ears" if kind == "mix" else role in allowed), "Wrong follow target for this scope")
        if not self.selected:
            require(song == self.song, "Only the first song can be made before the decision")
            if kind == "picture":
                require(self.common() in text, "Include the frozen common audio lines verbatim")
        if kind == "mix":
            mode = self.selected or self.session.get("offeredMode", self.session["requested"])
            require(mode != "original" and field(lines, "Mode") == mode, "Wrong or unavailable mix mode")

    def retry(self, task, target):
        matches = [path for role, task_id, dispatch, path in self.receipts()
                   if role != "retry" and dispatch == target and task_id == task]
        require(len(matches) == 1, "Reconcile missing or ambiguous failed receipt with Orca before retry")
        role = matches[0].relative_to(self.dispatch).parts[0]
        saved = read(saved_packet(self.dispatch / role))
        header = self.assignment(role, self.song, True, True)
        require(header in saved, "Original assignment no longer matches the Run")

    def videos(self, paths):
        args = ["--song", self.song]
        for path in paths:
            args.extend(["--video", local(path)])
        audio("trial", self.root, *args)

    def renders(self):
        require(read(self.trial / "song.txt").strip() == self.song, "Wrong trial song")
        pairs = {}
        for turn, _, folder in self.order_rows():
            work = local(self.trial / folder)
            packet = read(saved_packet(self.dispatch / f"trial-{turn}")).splitlines()
            require(field(packet, "Work") == str(work) and field(packet, "Song") == self.song
                    and field(packet, "Scope") == f"picture {self.song}", "Conflicting director assignment")
            render_dir = work / self.song / "renders"
            latest = load(render_dir / "720.latest.json")
            require(re.fullmatch(r"(?:r[0-9]{2,}/)?720\.mp4", latest["file"]), "Invalid render path")
            pairs[folder] = render_dir / latest["file"]
        return pairs

    def inputs(self, pairs):
        expected = field(self.common().splitlines(), "Audio SHA-256")
        inputs = {}
        for folder, path in pairs.items():
            work = self.trial / folder / self.song
            pointer = work / "renders/720.latest.json"
            latest = load(pointer)
            require(pointer.parent / latest["file"] == path and latest["sha256"] == sha(path)
                    and latest["common"] == expected and re.fullmatch("[0-9a-f]{64}", latest["content"]),
                    "Render, picture inputs or common audio changed")
            inputs[folder] = {"file": latest["file"], "video": latest["sha256"], "content": latest["content"],
                              "plan": sha(work / "plan.json"), "pointer": sha(pointer)}
        return inputs

    def current(self, pairs, sources):
        # The workshop recomputes Song.content only for the original render paths.
        # Anonymous remuxes are checked separately for their actual streams and timing.
        require(self.inputs(pairs) == sources, "Render no longer matches this publication")
        self.videos(pairs.values())
        require(self.inputs(pairs) == sources and self.session == load(self.root / "audio/session.json")
                and identity() == self.pins, "Trial inputs changed during handoff")

    def publication(self):
        initial = local(self.trial / ".original")
        require(initial.is_dir(), "No complete publication")
        versions = sorted((int(p.name[1:]), local(p)) for p in self.trial.iterdir()
                          if re.fullmatch(r"r[0-9]{2,}", p.name))
        active = versions[-1][1] if versions else initial
        for name in ("1.mp4", "2.mp4", "key.txt"):
            path = local(self.trial / name)
            require(path.is_file() and path.samefile(initial / name), "Incomplete publication. Reconcile before choose.")
        order = read(self.key)
        require(order in ("1 a\n2 b\n", "1 b\n2 a\n"), "Invalid publication key")
        record = load(active / "publication.json")
        require(record["key"] == order and record["order"] == read(self.order), "Conflicting anonymous records")
        paths = [active / "1.mp4", active / "2.mp4"]
        require(record["outputs"] == [sha(p) for p in paths], "Published files changed")
        return active, order, record

    def publish(self):
        require(not self.selected and not self.director.exists() and not self.film.exists(),
                "Trial is already closed")
        pairs = self.renders()
        sources = self.inputs(pairs)
        self.current(pairs, sources)
        initial = local(self.trial / ".original")
        dest = initial
        if initial.exists():
            # Finish interrupted installation of the first pair. Never replace an existing file.
            for name in ("1.mp4", "2.mp4", "key.txt"):
                path = local(self.trial / name)
                if not path.exists():
                    os.link(local(initial / name), path)
            active, order, record = self.publication()
            if record["sources"] == sources:
                self.videos([active / "1.mp4", active / "2.mp4"])
                self.current(pairs, sources)
                return self.trial if active == initial else active
            index = 1 if active == initial else int(active.name[1:]) + 1
            dest = self.trial / f"r{index:02d}"
        else:
            require(not any(local(self.trial / n).exists() for n in ("1.mp4", "2.mp4", "key.txt")),
                    "Publication evidence exists without its record")
            order = secrets.choice(["1 a\n2 b\n", "1 b\n2 a\n"])
        with TemporaryDirectory(dir=self.trial) as temp:
            stage = Path(temp) / "pair"
            stage.mkdir()
            outputs = []
            for line in order.splitlines():
                number, folder = line.split()
                path = stage / f"{number}.mp4"
                subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-n", "-i", pairs[folder],
                                "-map", "0:v:0", "-map", "0:a:0", "-map_metadata", "-1",
                                "-map_metadata:s", "-1", "-map_chapters", "-1", "-fflags", "+bitexact",
                                "-c", "copy", "-movflags", "+faststart", "-movie_timescale", "48000",
                                "-video_track_timescale", "60000", "-use_editlist", "1", path], check=True)
                outputs.append(path)
            self.videos(outputs)
            os.utime(outputs[1], ns=(outputs[0].stat().st_atime_ns, outputs[0].stat().st_mtime_ns))
            record = dict(key=order, order=read(self.order), sources=sources, outputs=[sha(p) for p in outputs])
            (stage / "publication.json").write_text(json.dumps(record))
            if dest == initial:
                (stage / "key.txt").write_text(order)
            self.current(pairs, sources)
            stage.rename(dest)
        if dest == initial:
            for name in ("1.mp4", "2.mp4", "key.txt"):
                os.link(initial / name, self.trial / name)
            return self.trial
        return dest

    def choose(self, number):
        require(self.selected and self.video == number, "Record both decisions and choose the matching number")
        require(not self.choice.exists(), "Trial already chosen. Use follow with the same director.")
        pairs = self.renders()
        active, order, record = self.publication()
        self.videos([active / "1.mp4", active / "2.mp4"])
        folder = order.splitlines()[number - 1].split()[1]
        row, = [row for row in self.order_rows() if row[2] == folder]
        source = self.trial / folder
        files = tree(source)
        self.current(pairs, record["sources"])
        choice = dict(video=number, song=self.song, director=row[1], folder=folder,
                      publication=active.name, sha256=record["outputs"][number - 1])
        if self.pending.exists():
            require(load(self.pending) == choice, "Interrupted handoff conflicts with the current choice")
        else:
            require(not self.director.exists() and not self.film.exists(), "Unrecorded director or film")
            create(self.pending, json.dumps(choice))
        if self.director.exists():
            require(self.film.exists() and read(self.director).strip() == row[1], "Conflicting director")
        with TemporaryDirectory(dir=self.root) as temp:
            stage = self.film if self.film.exists() else Path(temp) / "film"
            if stage != self.film:
                shutil.copytree(source, stage, symlinks=True)
            require(tree(stage) == files, "Film differs from the selected folder. Reconcile before proceeding.")
            self.current(pairs, record["sources"])
            require(tree(source) == files, "Selected folder changed during copy")
            if stage != self.film:
                stage.rename(self.film)
        if not self.director.exists():
            create(self.director, row[1] + "\n")
        os.link(self.pending, self.choice)
        for turn, family, work in self.order_rows():
            print(f"{number if work == folder else 3-number}.mp4 {family} (trial {turn})")


def tree(root):
    entries = {}
    for p in local(root).rglob("*"):
        entries[p.relative_to(root)] = None if local(p).is_dir() else sha(p)
    return entries


def main(args):
    if args == ["--identity"]:
        help_text = subprocess.check_output([*WORKSHOP, "--help"], text=True)
        require(MARK in help_text, "Workshop does not advertise Ensemble audio 1")
        print("\n".join(identity()))
        return
    root, action, *args = args
    require(Path(root).parent == PROJECT / "work/ensemble-flow", "Use a Run in the current video project")
    recovering = args[0] if action == "packet" and args[-1] == "recover-start" else None
    run = Run(Path(root), recovering)
    if action == "publish":
        dest = run.publish()
        print(dest / "1.mp4", dest / "2.mp4", sep="\n")
    elif action == "choose":
        require(args in (["1"], ["2"]), "Choose 1 or 2")
        run.choose(int(args[0]))
    elif action == "follow":
        run.follow(Path(args[0]), args[1])
    elif action == "retry":
        run.retry(*args)
    elif action == "packet":
        role, songs, preview, phase = args
        print(MARK)
        print(run.assignment(role, songs, preview == "1", phase == "recover-start"))
    else:
        raise SystemExit("Unknown handoff action")


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as error:
        raise SystemExit(f"Cannot complete handoff: {error}") from None
