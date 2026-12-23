# Practice simulator for the Airflow guide. It copies the parts of the Airflow 3 authoring API that the
# exercises use, records the DAG you write, and "runs" it with fake AWS services. It is not Airflow.
import sys, types, re, json, datetime as _dt, inspect, functools
from zoneinfo import ZoneInfo

class W: pass
_w = W()
def _reset():
    _w.dags = {}; _w.stack = []; _w.groups = []; _w.ctx = None; _w.vars = {}; _w.s3 = set(); _w.sent = []; _w.log = []; _w.calls = []
    _w.run = None
_reset()
def _log(*a): _w.log.append(" ".join(str(x) for x in a))

class AirflowException(Exception): pass
class AirflowFailException(AirflowException): pass
class AirflowSkipException(AirflowException): pass
class AirflowSensorTimeout(AirflowException): pass
class PokeReturnValue:
    def __init__(self, is_done, xcom_value=None): self.is_done, self.xcom_value = is_done, xcom_value

# ---------- pendulum ----------
class DateTime(_dt.datetime):
    def add(self, **k): return _pd(self + _dt.timedelta(**k))
    def subtract(self, **k): return _pd(self - _dt.timedelta(**k))
    def to_date_string(self): return self.strftime("%Y-%m-%d")
    def to_iso8601_string(self): return self.isoformat()
    @property
    def timezone_name(self): return str(self.tzinfo)
def _pd(d):
    return DateTime(d.year, d.month, d.day, d.hour, d.minute, d.second, d.microsecond, tzinfo=d.tzinfo or _dt.timezone.utc)
def _p_datetime(y, m, d, h=0, mi=0, s=0, us=0, tz="UTC"):
    return DateTime(y, m, d, h, mi, s, us, tzinfo=_dt.timezone.utc if tz in ("UTC", None) else (ZoneInfo(tz) if isinstance(tz, str) else tz))
def _p_parse(x, tz="UTC"):
    d = _dt.datetime.fromisoformat(x.replace("Z", "+00:00")); return _pd(d if d.tzinfo else d.replace(tzinfo=_dt.timezone.utc))

# ---------- assets, params, timetables ----------
class _Cond:
    def __init__(self, op, items): self.op, self.items = op, items
    def __and__(self, o): return _Cond("and", [self, o])
    def __or__(self, o): return _Cond("or", [self, o])
    def names(self): return set().union(*[i.names() for i in self.items])
    def ready(self, up): f = all if self.op == "and" else any; return f(i.ready(up) for i in self.items)
class Asset(_Cond):
    def __init__(self, name=None, uri=None, *, group="asset", extra=None, watchers=None):
        if name is None and uri is None: raise TypeError("Asset() requires either 'name' or 'uri'")
        self.name, self.uri, self.extra, self.watchers = name or uri, uri or name, extra or {}, watchers or []
    def names(self): return {self.name}
    def ready(self, up): return self.name in up
    def __hash__(self): return hash(self.name)
    def __eq__(self, o): return isinstance(o, Asset) and o.name == self.name
    def __repr__(self): return f"Asset({self.name!r})"
class Param:
    def __init__(self, default=None, description=None, **schema): self.default, self.description, self.schema = default, description, schema
    def resolve(self, v):
        t = self.schema.get("type"); ok = {"string": str, "integer": int, "boolean": bool, "number": (int, float), "array": list, "object": dict}
        ts = t if isinstance(t, list) else [t]
        if t and not any((x == "null" and v is None) or (x in ok and isinstance(v, ok[x]) and not (x == "integer" and isinstance(v, bool))) for x in ts):
            raise ValueError(f"Invalid input for param: {v!r} is not of type {t!r}")
        if "enum" in self.schema and v not in self.schema["enum"]: raise ValueError(f"Invalid input for param: {v!r} is not one of {self.schema['enum']}")
        if "minimum" in self.schema and v < self.schema["minimum"]: raise ValueError(f"{v!r} is less than the minimum of {self.schema['minimum']}")
        if "maximum" in self.schema and v > self.schema["maximum"]: raise ValueError(f"{v!r} is greater than the maximum of {self.schema['maximum']}")
        return v
class _TT:
    interval = False
    def __init__(self, cron, *, timezone, **k): self.cron, self.timezone, self.k = cron, timezone, k
class CronTriggerTimetable(_TT): pass
class CronDataIntervalTimetable(_TT): interval = True
    
# ---------- DAG ----------
_DAGARGS = "description schedule start_date end_date catchup max_active_runs max_active_tasks dagrun_timeout default_args tags doc_md params on_failure_callback on_success_callback render_template_as_native_obj owner_links access_control is_paused_upon_creation template_searchpath user_defined_macros user_defined_filters fail_fast dag_display_name deadline max_consecutive_failed_dag_runs".split()
class DAG:
    def __init__(self, dag_id, **k):
        for x in k:
            if x == "schedule_interval": raise TypeError("DAG.__init__() got an unexpected keyword argument 'schedule_interval' (removed in Airflow 3, use schedule)")
            if x not in _DAGARGS: raise TypeError(f"DAG.__init__() got an unexpected keyword argument '{x}'")
        self.dag_id = dag_id; self.kw = k
        self.schedule = k.get("schedule"); self.start_date = k.get("start_date"); self.catchup = k.get("catchup", False)
        self.max_active_runs = k.get("max_active_runs", 16); self.max_active_tasks = k.get("max_active_tasks", 16)
        self.default_args = k.get("default_args") or {}; self.tags = list(k.get("tags") or []); self.doc_md = k.get("doc_md")
        self.dagrun_timeout = k.get("dagrun_timeout"); self.on_failure_callback = k.get("on_failure_callback")
        self.params = {n: p if isinstance(p, Param) else Param(p) for n, p in (k.get("params") or {}).items()}
        self.tasks = {}; self.owner = self.default_args.get("owner", "airflow")
        if dag_id in _w.dags: _log(f"Warning: two DAGs use the id {dag_id!r}")
        _w.dags[dag_id] = self
    def __enter__(self): _w.stack.append(self); return self
    def __exit__(self, *a): _w.stack.pop()
    @property
    def task_ids(self): return list(self.tasks)
    def test(self, **k): return simulate(self)
def dag(dag_id=None, **k):
    def deco(f):
        @functools.wraps(f)
        def make(*a, **kw):
            with DAG(dag_id if isinstance(dag_id, str) else f.__name__, **k) as d:
                if not d.doc_md: d.doc_md = f.__doc__
                f(*a, **kw)
            return d
        return make
    return deco(dag_id) if callable(dag_id) else deco

# ---------- operators ----------
_RULES = "all_success all_failed all_done all_done_min_one_success all_done_setup_success one_success one_failed one_done none_failed none_failed_min_one_success none_skipped always".split()
_BASE = dict(owner=None, retries=0, retry_delay=_dt.timedelta(minutes=5), retry_exponential_backoff=0, max_retry_delay=None, execution_timeout=None,
    trigger_rule="all_success", depends_on_past=False, wait_for_downstream=False, pool="default_pool", pool_slots=1, priority_weight=1, weight_rule="downstream",
    queue="default", outlets=None, inlets=None, on_failure_callback=None, on_success_callback=None, on_retry_callback=None, on_execute_callback=None, on_skipped_callback=None,
    params=None, doc_md=None, max_active_tis_per_dag=None, max_active_tis_per_dagrun=None, map_index_template=None, email=None, email_on_failure=None, email_on_retry=None,
    start_date=None, end_date=None, executor=None, do_xcom_push=True, task_display_name=None)
class _Dep:
    def __rshift__(self, o): _link(self, o); return o
    def __lshift__(self, o): _link(o, self); return o
    def __rrshift__(self, o): _link(o, self); return self
    def __rlshift__(self, o): _link(self, o); return self
    def set_downstream(self, o): _link(self, o)
    def set_upstream(self, o): _link(o, self)
def _ops(x, side):
    if isinstance(x, (list, tuple)): return [t for i in x for t in _ops(i, side)]
    if isinstance(x, XComArg): return [x.op]
    if isinstance(x, BaseOperator): return [x]
    if isinstance(x, TaskGroup): return x.leaves() if side == "l" else x.roots()
    if inspect.isfunction(x) or hasattr(x, "_is_task"): raise TypeError(f"'{getattr(x, '__name__', 'task')}' was not called. Use {getattr(x, '__name__', 'task')}() when you set dependencies")
    raise TypeError(f"Relationships can only be set between Operators; received {type(x).__name__}")
def _link(a, b):
    for u in _ops(a, "l"):
        for d in _ops(b, "r"):
            if u is not d and u.task_id not in d.upstream: d.upstream.append(u.task_id)
def chain(*xs):
    for a, b in zip(xs, xs[1:]):
        if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
            if len(a) != len(b): raise AirflowException("Chain not supported for different length Iterable")
            for x, y in zip(a, b): _link(x, y)
        else: _link(a, b)
def cross_downstream(a, b): _link(a, b)
def _find(x, out):
    if isinstance(x, XComArg): out.append(x)
    elif isinstance(x, (list, tuple, set)): [_find(i, out) for i in x]
    elif isinstance(x, dict): [_find(i, out) for i in x.values()]
    return out
class _Meta(type):
    def __call__(cls, *a, **k):
        if a: raise AirflowException("Use keyword arguments when initializing operators")
        d = _w.stack[-1] if _w.stack else k.get("dag"); k.pop("dag", None)
        k = {**{x: v for x, v in (d.default_args if d else {}).items() if x in _BASE or x in getattr(cls, "_spec", ({}, {}))[0] or x in getattr(cls, "_spec", ({}, {}))[1]}, **k}
        o = cls.__new__(cls); o._raw = dict(k); o.__init__(**k)
        if not hasattr(o, "task_id"): raise AirflowException(f"{cls.__name__}: call super().__init__(**kwargs) in your operator")
        for f in o.template_fields:
            if not hasattr(o, f): raise AttributeError(f"Missing template field '{f}' on {cls.__name__}: set self.{f} in __init__")
        o._register(d); return o
class BaseOperator(_Dep, metaclass=_Meta):
    template_fields = (); template_ext = (); _args = ()
    def __init__(self, task_id=None, **k):
        if task_id is None: raise AirflowException("missing keyword argument 'task_id'")
        if not re.fullmatch(r"[\w.\-]+", task_id): raise AirflowException(f"The key {task_id!r} has to be made of alphanumeric characters, dashes, dots, and underscores exclusively")
        for x, v in _BASE.items(): setattr(self, x, k.pop(x, v))
        if k: raise TypeError(f"Invalid arguments were passed to {type(self).__name__} (task_id: {task_id}). Invalid arguments were:\n**kwargs: {k}")
        if self.trigger_rule not in _RULES: raise AirflowException(f"The trigger_rule must be one of {_RULES}; received {self.trigger_rule!r}")
        self.label = task_id; self.task_id = ".".join([g.group_id for g in _w.groups] + [task_id])
        self.upstream = []; self.is_teardown = False; self.is_setup = False; self.setups = []; self.mapped = None
        self.outlets = list(self.outlets or []) if isinstance(self.outlets, (list, tuple, type(None))) else [self.outlets]
    def _register(self, d):
        self.dag = d
        if d is None: return
        base, i = self.task_id, 1
        while self.task_id in d.tasks:
            if not getattr(self, "_auto", False): raise AirflowException(f"Task id '{base}' has already been added to the DAG")
            self.task_id = f"{base}__{i}"; i += 1
        d.tasks[self.task_id] = self
        for g in _w.groups: g.children.append(self)
        for x in _find([v for v in self._raw.values()], []): _link(x, self)
    @classmethod
    def partial(cls, **k): return _Partial(cls, k)
    @property
    def output(self): return XComArg(self)
    @property
    def downstream(self): return [t.task_id for t in self.dag.tasks.values() if self.task_id in t.upstream]
    def as_setup(self): self.is_setup = True; return self
    def as_teardown(self, setups=None, on_failure_fail_dagrun=False):
        self.is_teardown = True; self.trigger_rule = "all_done_setup_success"
        for s in ([] if setups is None else setups if isinstance(setups, (list, tuple)) else [setups]):
            s = s.op if isinstance(s, XComArg) else s; s.is_setup = True; self.setups.append(s.task_id); _link(s, self)
        return self
    class _L:
        def info(self, m, *a): _log("  INFO  " + (m % a if a else str(m)))
        warning = error = debug = info
    log = _L()
    def execute(self, context): raise NotImplementedError(f"{type(self).__name__}.execute() is not implemented")
class _Partial:
    def __init__(self, cls, k): self.cls, self.k = cls, k
    def _mk(self, m, kind):
        for x in m:
            if x in self.k: raise TypeError(f"unmappable or already specified argument: {x!r}")
        sample = {x: (v if isinstance(v, XComArg) else (v[0] if v else None)) for x, v in m.items()} if kind == "expand" else {}
        o = self.cls(**{**self.k, **sample}) if kind == "expand" else self.cls(**{**self.k, **(m["kw"][0] if isinstance(m["kw"], list) else {})})
        o.mapped = (kind, m)
        for x in _find(list(m.values()), []): _link(x, o)
        return o
    def expand(self, **m):
        for x, v in m.items():
            if not isinstance(v, (list, tuple, dict, XComArg)): raise ValueError(f"expand() got an unexpected type {type(v).__name__!r} for keyword argument {x!r}")
        return self._mk(m, "expand")
    def expand_kwargs(self, kw): return self._mk({"kw": kw}, "kwargs")
class XComArg(_Dep):
    def __init__(self, op, key=None, fn=None): self.op, self.key, self.fn = op, key, fn
    def __getitem__(self, k): return XComArg(self.op, k)
    def map(self, fn): return XComArg(self.op, self.key, fn)
    @property
    def operator(self): return self.op
    def __iter__(self): raise TypeError("'XComArg' object is not iterable: its value does not exist until the task runs. Use .expand() to loop over it")
    def __len__(self): raise TypeError("object of type 'XComArg' has no len(): its value does not exist until the task runs")
    def as_teardown(self, **k): self.op.as_teardown(**k); return self
    def as_setup(self): self.op.as_setup(); return self
    def __str__(self): return f"{{{{ ti.xcom_pull(task_ids='{self.op.task_id}') }}}}"
class TaskGroup(_Dep):
    def __init__(self, group_id, **k): self.group_id, self.children = group_id, []
    def __enter__(self): _w.groups.append(self); return self
    def __exit__(self, *a): _w.groups.pop()
    def roots(self): ids = {c.task_id for c in self.children}; return [c for c in self.children if not ids & set(c.upstream)]
    def leaves(self): ids = {u for c in self.children for u in c.upstream}; return [c for c in self.children if c.task_id not in ids]
def task_group(f=None, *, group_id=None, **k):
    def deco(fn):
        n = {"i": 0}
        def call(*a, **kw):
            gid = group_id or fn.__name__; gid = gid if n["i"] == 0 else f"{gid}__{n['i']}"; n["i"] += 1
            with TaskGroup(gid) as g: r = fn(*a, **kw)
            return r if isinstance(r, (XComArg,)) else g
        def override(**o):
            return task_group(fn, group_id=o.get("group_id"))
        call.override = override; call.__name__ = fn.__name__; return call
    return deco(f) if f else deco

# ---------- @task ----------
class PythonOperator(BaseOperator):
    _spec = ({}, {}); kind = "python"; template_fields = ("op_args", "op_kwargs", "templates_dict")
    def __init__(self, *, python_callable, op_args=None, op_kwargs=None, templates_dict=None, show_return_value_in_logs=True, **k):
        if not callable(python_callable): raise AirflowException("`python_callable` param must be callable")
        self.python_callable, self.op_args, self.op_kwargs, self.templates_dict = python_callable, op_args or [], op_kwargs or {}, templates_dict
        super().__init__(**k)
    def execute(self, context):
        f = self.python_callable; sig = inspect.signature(f); kw = dict(self.op_kwargs)
        bound = list(sig.parameters)[:len(self.op_args)]; var = any(p.kind == p.VAR_KEYWORD for p in sig.parameters.values())
        for n, v in context.items():
            if (n in sig.parameters or var) and n not in kw and n not in bound: kw[n] = v
        r = f(*self.op_args, **kw)
        return list(r) if inspect.isgenerator(r) else r
class BranchPythonOperator(PythonOperator): kind = "branch"
class ShortCircuitOperator(PythonOperator): kind = "short"
class _Deco(PythonOperator): _auto = True
class _DBranch(_Deco): kind = "branch"
class _DShort(_Deco): kind = "short"
class _DSensor(_Deco):
    kind = "sensor"
    def __init__(self, poke_interval=60, timeout=604800, mode="poke", soft_fail=False, **k): self.poke_interval, self.timeout, self.mode, self.soft_fail = poke_interval, timeout, mode, soft_fail; super().__init__(**k)
    def execute(self, c):
        for i in range(50):
            r = super().execute(c); d = r.is_done if isinstance(r, PokeReturnValue) else bool(r)
            _log(f"  poke #{i+1}: {'condition met' if d else f'not yet, wait {self.poke_interval}s'}")
            if d: return r.xcom_value if isinstance(r, PokeReturnValue) else None
            if (i + 1) * float(self.poke_interval) > float(self.timeout): break
        raise AirflowSensorTimeout("Sensor has timed out")
class BashOperator(BaseOperator):
    _spec = ({}, {}); template_fields = ("bash_command", "env")
    def __init__(self, *, bash_command, env=None, append_env=False, cwd=None, **k): self.bash_command, self.env, self.cwd = bash_command, env, cwd; super().__init__(**k)
    def execute(self, c):
        _log("  $ " + str(self.bash_command)); m = re.match(r"""\s*echo\s+["']?(.*?)["']?\s*$""", str(self.bash_command)); 
        if re.search(r"\bexit [1-9]", str(self.bash_command)): raise AirflowException("Bash command failed. The command returned a non-zero exit code 1.")
        return m.group(1) if m else ""
class _DBash(BashOperator):
    _auto = True
    def __init__(self, *, python_callable, op_args=None, op_kwargs=None, **k): self.f, self.a, self.kw2 = python_callable, op_args or [], op_kwargs or {}; super().__init__(bash_command="", **k)
    def execute(self, c):
        p = PythonOperator.__new__(PythonOperator); p.python_callable, p.op_args, p.op_kwargs = self.f, self.a, self.kw2
        self.bash_command = PythonOperator.execute(p, c); return super().execute(c)
def _mk_task(cls):
    def task(f=None, **k):
        def deco(fn, extra=None, part=None):
            kw = {**k, **(extra or {})}; kw.pop("multiple_outputs", None); req = kw.pop("requirements", None); kw.pop("system_site_packages", None); kw.pop("python_version", None); kw.pop("python", None)
            tid = kw.pop("task_id", fn.__name__); part = part or {}
            def build(a, b):
                sig = inspect.signature(fn)
                try: sig.bind_partial(*a, **b)
                except TypeError as e: raise TypeError(f"{fn.__name__}(): {e}")
                ctx = set(_CTX)
                miss = [n for n, p in sig.parameters.items() if p.default is p.empty and p.kind in (0, 1, 3) and n not in b and n not in part and n not in ctx and n not in list(sig.parameters)[:len(a)]]
                if miss: raise TypeError(f"missing a required argument: '{miss[0]}' when calling {fn.__name__}()")
                return cls(task_id=tid, python_callable=fn, op_args=list(a), op_kwargs=dict(b), **kw)
            def call(*a, **b):
                o = build(a, {**part, **b})
                if not _w.stack: _log(f"Warning: task {tid} was called outside a DAG")
                return XComArg(o)
            def expand(**m):
                for x, v in m.items():
                    if x not in inspect.signature(fn).parameters: raise TypeError(f"{fn.__name__}.expand() got an unexpected keyword argument '{x}'")
                    if not isinstance(v, (list, tuple, dict, XComArg)): raise ValueError(f"expand() got an unexpected type {type(v).__name__!r} for keyword argument {x!r}")
                o = cls(task_id=tid, python_callable=fn, op_args=[], op_kwargs={**part, **m}, **kw); o.mapped = ("task", m); return XComArg(o)
            def expand_kwargs(v): o = cls(task_id=tid, python_callable=fn, op_args=[], op_kwargs={**part, "_": v}, **kw); o.op_kwargs.pop("_"); o.mapped = ("tkw", {"kw": v}); return XComArg(o)
            call.expand, call.expand_kwargs = expand, expand_kwargs
            call.override = lambda **o: deco(fn, {**(extra or {}), **o}, part)
            call.partial = lambda **p: deco(fn, extra, {**part, **p})
            call.function = fn; call._is_task = True; call.__name__ = fn.__name__; call.__doc__ = fn.__doc__
            return call
        return deco(f) if callable(f) else deco
    return task
_CTX = "ds ds_nodash ts logical_date data_interval_start data_interval_end run_id dag_run ti task_instance task dag params var conn triggering_asset_events outlet_events inlet_events macros".split()
task = _mk_task(_Deco); task.branch = _mk_task(_DBranch); task.short_circuit = _mk_task(_DShort); task.sensor = _mk_task(_DSensor); task.bash = _mk_task(_DBash)
task.virtualenv = task.external_python = task.docker = task.kubernetes = task
def setup(f):
    c = task(f)
    def call(*a, **k): return c(*a, **k).as_setup()
    call.__name__ = f.__name__; call._is_task = True; return call
def teardown(f=None, **o):
    def deco(fn):
        c = task(fn)
        def call(*a, **k):
            x = c(*a, **k); x.op.is_teardown = True; x.op.trigger_rule = "all_done_setup_success"
            for u in x.op.upstream:
                if x.op.dag.tasks[u].is_setup: x.op.setups.append(u)
            return x
        call.__name__ = fn.__name__; call._is_task = True; return call
    return deco(f) if f else deco

class EmptyOperator(BaseOperator):
    _spec = ({}, {})
    def execute(self, c): return None

# ---------- fake AWS operators ----------
def _opclass(name, req, opt, tmpl, body, one_of=None):
    opt = {**opt, "aws_conn_id": "aws_default", "region_name": None, "verify": None, "botocore_config": None}
    def __init__(self, **k):
        for r in req:
            if r not in k: raise AirflowException(f"missing keyword argument '{r}'")
        for r in req: setattr(self, r, k.pop(r))
        for o, v in opt.items(): setattr(self, o, k.pop(o, v))
        BaseOperator.__init__(self, **k)
    c = _Meta(name, (BaseOperator,), {"__init__": __init__, "template_fields": tuple(tmpl), "_spec": (set(req), set(opt)), "execute": lambda self, ctx: body(self, ctx)}); return c
def _call(svc, op, **d): _w.calls.append({"svc": svc, "task": op.task_id, **d}); 
_wait = dict(wait_for_completion=True, deferrable=False, waiter_delay=30, waiter_max_attempts=60)
def _glue(o, c): _call("glue", o, job=o.job_name, args=o.script_args); _log(f"  AWS Glue job {o.job_name} started with {json.dumps(o.script_args)}"); _log(f"  AWS Glue job {o.job_name} status: SUCCEEDED"); return "jr_" + str(abs(hash(o.job_name)) % 10**8)
GlueJobOperator = _opclass("GlueJobOperator", [], dict(job_name="aws_glue_default_job", script_args={}, job_desc=None, script_location=None, concurrent_run_limit=None, retry_limit=0, num_of_dpus=None, iam_role_name=None, iam_role_arn=None, create_job_kwargs=None, run_job_kwargs=None, verbose=False, replace_script_file=False, update_config=False, job_poll_interval=6, stop_job_run_on_kill=False, sleep_before_return=0, **_wait), ["job_name", "script_args", "script_location"], _glue)
def _ath(o, c): _call("athena", o, sql=o.query, db=o.database); _log("  Athena query: " + " ".join(str(o.query).split())[:300]); _log("  Query state: SUCCEEDED"); return "qid-" + o.task_id
AthenaOperator = _opclass("AthenaOperator", ["query", "database"], dict(output_location=None, workgroup="primary", client_request_token=None, query_execution_context=None, result_configuration=None, sleep_time=30, max_polling_attempts=None, catalog="AwsDataCatalog", log_query=True, deferrable=False), ["query", "database", "output_location", "workgroup"], _ath)
def _rs(o, c): _call("redshift", o, sql=o.sql); _log("  Redshift Data API: " + " ".join(str(o.sql).split())[:300]); return ["stmt-" + o.task_id]
RedshiftDataOperator = _opclass("RedshiftDataOperator", ["sql"], dict(database=None, cluster_identifier=None, workgroup_name=None, db_user=None, parameters=None, secret_arn=None, statement_name=None, with_event=False, wait_for_completion=True, poll_interval=10, return_sql_result=False, deferrable=False, session_id=None, session_keep_alive_seconds=None), ["sql", "database", "cluster_identifier", "workgroup_name"], _rs)
def _s3k(o, c):
    ks = o.bucket_key if isinstance(o.bucket_key, (list, tuple)) else [o.bucket_key]
    for k in ks:
        full = k if str(k).startswith("s3://") else f"s3://{o.bucket_name}/{k}"; ok = full in _w.s3 if not o.wildcard_match else any(re.fullmatch(re.escape(full).replace(r"\*", ".*"), x) for x in _w.s3)
        _log(f"  Poking for key: {full} -> {'found' if ok else 'not there'}")
        if not ok:
            if o.soft_fail: raise AirflowSkipException("soft_fail")
            raise AirflowSensorTimeout("Sensor has timed out")
S3KeySensor = _opclass("S3KeySensor", ["bucket_key"], dict(bucket_name=None, wildcard_match=False, check_fn=None, use_regex=False, poke_interval=60, timeout=604800, mode="poke", soft_fail=False, exponential_backoff=False, silent_fail=False, deferrable=False), ["bucket_key", "bucket_name"], _s3k)
def _sns(o, c): _w.sent.append({"via": "sns", "task": o.task_id, "subject": o.subject, "message": o.message}); _log(f"  SNS publish: {o.message}")
SnsPublishOperator = _opclass("SnsPublishOperator", ["target_arn", "message"], dict(subject=None, message_attributes=None, message_deduplication_id=None, message_group_id=None), ["target_arn", "message", "subject"], _sns)
def _lam(o, c): _call("lambda", o, fn=o.function_name, payload=o.payload); _log(f"  Lambda {o.function_name} invoked with {o.payload}"); return '{"statusCode": 200}'
LambdaInvokeFunctionOperator = _opclass("LambdaInvokeFunctionOperator", ["function_name"], dict(payload=None, log_type=None, qualifier=None, invocation_type=None, client_context=None, keep_empty_log_lines=True), ["function_name", "payload"], _lam)
def _emr(o, c): _call("emr", o, driver=o.job_driver); _log("  EMR Serverless job run: SUCCESS"); return "00emr" + o.task_id
EmrServerlessStartJobOperator = _opclass("EmrServerlessStartJobOperator", ["application_id", "execution_role_arn", "job_driver"], dict(configuration_overrides=None, client_request_token="", config=None, name=None, cancel_on_kill=True, deferrable=False, enable_application_ui_links=False, wait_for_completion=True, waiter_delay=60, waiter_max_attempts=None), ["application_id", "execution_role_arn", "job_driver", "configuration_overrides", "name"], _emr)
def _sfn(o, c): _call("sfn", o, arn=o.state_machine_arn); _log(f"  Step Functions execution started: {o.state_machine_arn}"); return o.state_machine_arn + ":run"
StepFunctionStartExecutionOperator = _opclass("StepFunctionStartExecutionOperator", ["state_machine_arn"], dict(name=None, is_redrive_execution=False, state_machine_input=None, waiter_max_attempts=30, waiter_delay=60, deferrable=False), ["state_machine_arn", "name", "state_machine_input"], _sfn)
def _crawl(o, c): _call("crawler", o, cfg=o.config); _log("  Glue crawler finished"); return o.config.get("Name")
GlueCrawlerOperator = _opclass("GlueCrawlerOperator", ["config"], dict(poll_interval=5, wait_for_completion=True, deferrable=False), ["config"], _crawl)
def _trig(o, c): _w.calls.append({"svc": "trigger", "task": o.task_id, "dag": o.trigger_dag_id, "conf": o.conf}); _log(f"  Triggered DAG {o.trigger_dag_id} with conf {o.conf}")
TriggerDagRunOperator = _opclass("TriggerDagRunOperator", ["trigger_dag_id"], dict(trigger_run_id=None, conf=None, logical_date=None, reset_dag_run=False, wait_for_completion=False, poke_interval=60, allowed_states=None, failed_states=None, deferrable=False), ["trigger_dag_id", "conf", "trigger_run_id"], _trig)
class SnsNotifier:
    def __init__(self, *, message, target_arn=None, subject=None, aws_conn_id="aws_default", region_name=None, message_attributes=None): self.target_arn, self.message, self.subject = target_arn, message, subject
    def __call__(self, *a):
        c = a[0] if a else {}; m = _render(self.message, c); _w.sent.append({"via": "notifier", "task": c["ti"].task_id if "ti" in c else None, "subject": self.subject and _render(self.subject, c), "message": m}); _log("  SNS alert: " + m)
class S3Hook:
    def __init__(self, aws_conn_id="aws_default", **k): pass
    def _b(self, key, b): return key if str(key).startswith("s3://") else f"s3://{b}/{key}"
    def list_keys(self, bucket_name=None, prefix=None, delimiter=None, **k):
        p = f"s3://{bucket_name}/"; return sorted(x[len(p):] for x in _w.s3 if x.startswith(p + (prefix or "")))
    def check_for_key(self, key, bucket_name=None): return self._b(key, bucket_name) in _w.s3
    def check_for_prefix(self, prefix, delimiter="/", bucket_name=None): return any(x.startswith(f"s3://{bucket_name}/{prefix}") for x in _w.s3)
    def load_string(self, string_data, key, bucket_name=None, replace=False, **k):
        f = self._b(key, bucket_name)
        if f in _w.s3 and not replace: raise ValueError(f"The key {key} already exists.")
        _w.s3.add(f); _log(f"  wrote {f}")
    def delete_objects(self, bucket, keys):
        for k in ([keys] if isinstance(keys, str) else keys): _w.s3.discard(f"s3://{bucket}/{k}")
class Variable:
    @staticmethod
    def get(k, default=None, deserialize_json=False):
        if _w.run is None: _w.parse_var = True
        v = _w.vars.get(k, default)
        if v is None: raise KeyError(f"Variable {k} does not exist")
        return json.loads(v) if deserialize_json and isinstance(v, str) else v
def get_current_context():
    if _w.ctx is None: raise RuntimeError("Current context was requested but no context was found! Are you running within an Airflow task?")
    return _w.ctx

# ---------- templates ----------
class _Macros:
    @staticmethod
    def ds_add(ds, days): return (_dt.date.fromisoformat(str(ds)) + _dt.timedelta(days=days)).isoformat()
    @staticmethod
    def ds_format(ds, a, b): return _dt.datetime.strptime(str(ds), a).strftime(b)
    datetime, timedelta = _dt.datetime, _dt.timedelta
def _render(v, ctx):
    if isinstance(v, XComArg): return _resolve(v)
    if isinstance(v, str) and ("{{" in v or "{%" in v):
        import jinja2
        e = jinja2.Environment(undefined=jinja2.StrictUndefined); e.filters.update(ds=lambda d: d.strftime("%Y-%m-%d"), ds_nodash=lambda d: d.strftime("%Y%m%d"), ts=lambda d: d.isoformat())
        return e.from_string(v).render(**ctx)
    if isinstance(v, dict): return {k: _render(x, ctx) for k, x in v.items()}
    if isinstance(v, (list, tuple)): return type(v)(_render(x, ctx) for x in v)
    return v
def _resolve(x):
    v = _w.run["xcom"].get(x.op.task_id)
    if x.key is not None: v = v[x.key]
    return [x.fn(i) for i in v] if x.fn else v
def _deep(v):
    if isinstance(v, XComArg): return _resolve(v)
    if isinstance(v, dict): return {k: _deep(i) for k, i in v.items()}
    if isinstance(v, (list, tuple)): return type(v)(_deep(i) for i in v)
    return v

# ---------- run a DAG ----------
class _Obj:
    def __init__(self, **k): self.__dict__.update(k)
class _TI(_Obj):
    def xcom_pull(self, task_ids=None, key="return_value", **k):
        g = lambda t: _w.run["xcom"].get(t); return [g(t) for t in task_ids] if isinstance(task_ids, (list, tuple)) else g(task_ids)
    def xcom_push(self, key, value): _w.run["xcom"][self.task_id + ":" + key] = value
class _OE(dict):
    def __missing__(self, k): self[k] = _OBJ = _Obj(extra={}); return _OBJ
def order(d):
    seen, out, st = set(), [], []
    def go(t):
        if t in seen: return
        if t in st: raise AirflowException("Cycle detected in Dag: " + " -> ".join(st[st.index(t):] + [t]))
        st.append(t)
        for u in d.tasks[t].upstream: go(u)
        st.pop(); seen.add(t); out.append(t)
    for t in d.tasks: go(t)
    return out
def _rule(r, s):
    n = len(s); ok, bad, sk = s.count("success"), s.count("failed") + s.count("upstream_failed"), s.count("skipped")
    if n == 0 or r == "always": return "run"
    if r == "all_success": return "run" if ok == n else "upstream_failed" if bad else "skipped"
    if r == "all_failed": return "run" if bad == n else "skipped"
    if r in ("all_done", "one_done"): return "run"
    if r == "all_done_min_one_success": return "run" if ok else ("upstream_failed" if bad else "skipped")
    if r == "one_success": return "run" if ok else "upstream_failed" if bad else "skipped"
    if r == "one_failed": return "run" if bad else "skipped"
    if r == "none_failed": return "run" if not bad else "upstream_failed"
    if r == "none_failed_min_one_success": return "upstream_failed" if bad else "run" if ok else "skipped"
    if r == "none_skipped": return "run" if not sk else "skipped"
def simulate(d, date="2026-12-24T02:00:00", fail=None, s3=(), params=None, vars=None, events=None):
    """fail={'task': n} makes the first n tries fail ('always' = every try)."""
    fail = fail or {}; _w.s3 = set(s3); _w.vars = dict(vars or {}); _w.sent = []; _w.calls = []; _w.log = []
    ld = _p_parse(date); sch = d.schedule; iv = isinstance(sch, _TT) and sch.interval
    if iv:
        f = sch.cron.split(); step = _dt.timedelta(hours=1) if f and f[1] == "*" else _dt.timedelta(days=1); start, end, lg = _pd(ld - step), ld, _pd(ld - step)
    else: start = end = lg = ld
    prm = {k: p.default for k, p in d.params.items()}; prm.update(params or {})
    for k, p in d.params.items(): prm[k] = p.resolve(prm[k])
    st, tries, tl = {}, {}, []; _w.run = {"xcom": {}, "state": st}; evs = []
    dr = _Obj(run_id="scheduled__" + lg.isoformat(), logical_date=lg, run_after=ld, conf=params or {}, dag_id=d.dag_id, run_type="scheduled", partition_key=None)
    def base(t, n): return dict(ds=lg.to_date_string(), ds_nodash=lg.strftime("%Y%m%d"), ts=lg.isoformat(), logical_date=lg, data_interval_start=start, data_interval_end=end, run_id=dr.run_id, dag_run=dr,
        ti=(ti := _TI(task_id=t.task_id, try_number=n, dag_id=d.dag_id, map_index=-1, log_url="http://localhost:8080/log")), task_instance=ti, task=t, dag=d, params=prm, macros=_Macros, var=_Obj(value=_Obj(**_w.vars), json=_Obj()), outlet_events=_OE(), triggering_asset_events=events or {}, conn=_Obj())
    for tid in order(d):
        t = d.tasks[tid]
        if st.get(tid) == "skipped": tl.append([tid, "skipped"]); continue
        ups = [st[u] for u in t.upstream]; r = _rule(t.trigger_rule, ups) if not t.is_teardown else ("run" if all(st[x] == "success" for x in t.setups) else "skipped")
        if r != "run": st[tid] = r; tl.append([tid, r]); continue
        n = 0
        while True:
            n += 1; tries[tid] = n; tl.append([tid, "running", n]); ctx = base(t, n); _w.ctx = ctx; _log(f"[{tid}] try {n} running")
            try:
                k = fail.get(tid)
                if k == "always" or (isinstance(k, int) and n <= k): raise AirflowException("simulated failure")
                if t.mapped:
                    kind, m = t.mapped; m = {a: _deep(b) for a, b in m.items()}; res = []
                    if kind in ("tkw", "kwargs"): combos = m["kw"]
                    else:
                        combos = [{}]
                        for a, b in m.items(): combos = [{**c, a: x} for c in combos for x in (b.items() if isinstance(b, dict) else b)]
                    if len(combos) > 1024: raise AirflowException("unmappable: more than max_map_length (1024) copies")
                    _w.run.setdefault("maps", {})[tid] = len(combos)
                    if not combos: raise AirflowSkipException("mapped over an empty list")
                    for i, c in enumerate(combos):
                        o = object.__new__(type(t)); o.__dict__.update(t.__dict__); _log(f"  map index {i}: {c}"); ctx["ti"].map_index = i
                        if kind in ("task", "tkw"): o.op_kwargs = {**t.op_kwargs, **c}
                        else:
                            for a, b in c.items(): setattr(o, a, b)
                        for f in o.template_fields: setattr(o, f, _render(_deep(getattr(o, f)), ctx))
                        ctx["task"] = o; res.append(o.execute(ctx))
                    v = res
                else:
                    o = object.__new__(type(t)); o.__dict__.update(t.__dict__)
                    for a, b in list(o.__dict__.items()):
                        if a not in ("upstream", "dag", "_raw") and _find(b, []): setattr(o, a, _deep(b))
                    for f in o.template_fields: setattr(o, f, _render(getattr(o, f), ctx))
                    v = o.execute(ctx)
                _w.run["xcom"][tid] = v
                if v is not None: _log(f"  returned: {str(v)[:200]}")
                st[tid] = "success"; tl.append([tid, "success"])
                for a in t.outlets: evs.append({"asset": a, "extra": ctx["outlet_events"][a].extra if a in ctx["outlet_events"] else {}})
                if t.on_success_callback: [c(ctx) for c in (t.on_success_callback if isinstance(t.on_success_callback, list) else [t.on_success_callback])]
                kind = getattr(t, "kind", None)
                if kind == "branch":
                    want = [] if v is None else [v] if isinstance(v, str) else list(v); dn = t.downstream
                    pre = tid.rsplit(".", 1)[0] + "." if "." in tid else ""; want = [w if w in d.tasks else pre + w for w in want]
                    for w in want:
                        if w not in d.tasks: raise AirflowException(f"'branch_task_ids' must contain only valid task_ids. Invalid tasks found: {{'{w}'}}")
                    keep = set(want); q = list(want)
                    while q:
                        for x in d.tasks[q.pop()].downstream:
                            if x not in keep: keep.add(x); q.append(x)
                    for x in dn:
                        if x not in keep: st[x] = "skipped"
                if kind == "short" and not v:
                    q = list(t.downstream)
                    while q: x = q.pop(); st[x] = "skipped"; q += d.tasks[x].downstream
                break
            except AirflowSkipException as e: st[tid] = "skipped"; tl.append([tid, "skipped"]); _log(f"  skipped: {e}"); break
            except Exception as e:
                _log(f"  {type(e).__name__}: {e}"); ctx["exception"] = e; cb = t.on_retry_callback
                if n <= int(t.retries or 0) and not isinstance(e, AirflowFailException): tl.append([tid, "up_for_retry", n]); (cb and [c(ctx) for c in (cb if isinstance(cb, list) else [cb])]); continue
                st[tid] = "failed"; tl.append([tid, "failed"]); _w.run.setdefault("err", {})[tid] = f"{type(e).__name__}: {e}"; cb = t.on_failure_callback
                if cb: [c(ctx) for c in (cb if isinstance(cb, list) else [cb])]
                break
        _w.ctx = None
    ups = {u for t in d.tasks.values() if not t.is_teardown for u in t.upstream}
    leaves = [x for x, t in d.tasks.items() if x not in ups and not t.is_teardown]
    state = "failed" if any(st[x] in ("failed", "upstream_failed") for x in leaves) else "success"
    if state == "failed" and d.on_failure_callback and leaves:
        c = base(d.tasks[leaves[0]], 1); [f(c) for f in (d.on_failure_callback if isinstance(d.on_failure_callback, list) else [d.on_failure_callback])]
    out = _Obj(state=state, st=dict(st), tries=tries, timeline=tl, xcom=dict(_w.run["xcom"]), maps=dict(_w.run.get("maps", {})), errors=dict(_w.run.get("err", {})), sent=list(_w.sent), calls=list(_w.calls), s3=set(_w.s3), events=evs, assets={e["asset"].name for e in evs}, log="\n".join(_w.log))
    _w.run = None; return out

# ---------- register the fake modules ----------
def _install():
    g = globals()
    def mod(name, *names, **extra):
        parts = name.split(".")
        for i in range(1, len(parts) + 1):
            n = ".".join(parts[:i])
            if n not in sys.modules or not hasattr(sys.modules[n], "_mini"):
                m = types.ModuleType(n); m._mini = True; m.__path__ = []; sys.modules[n] = m
                if i > 1: setattr(sys.modules[".".join(parts[:i-1])], parts[i-1], m)
        m = sys.modules[name]
        for x in names: setattr(m, x, g[x])
        for k, v in extra.items(): setattr(m, k, v)
    mod("airflow.sdk", "DAG", "dag", "task", "task_group", "TaskGroup", "Asset", "Param", "Variable", "BaseOperator", "chain", "cross_downstream", "get_current_context", "setup", "teardown", "PokeReturnValue", "XComArg", Context=dict)
    mod("airflow.sdk.bases.sensor", "PokeReturnValue")
    mod("airflow.sdk.exceptions", "AirflowException", "AirflowFailException", "AirflowSkipException")
    mod("airflow.exceptions", "AirflowException", "AirflowFailException", "AirflowSkipException", "AirflowSensorTimeout")
    mod("airflow.timetables.trigger", "CronTriggerTimetable"); mod("airflow.timetables.interval", "CronDataIntervalTimetable")
    S = "airflow.providers.standard.operators."
    mod(S + "empty", "EmptyOperator"); mod(S + "bash", "BashOperator"); mod(S + "python", "PythonOperator", "BranchPythonOperator", "ShortCircuitOperator"); mod(S + "trigger_dagrun", "TriggerDagRunOperator")
    A = "airflow.providers.amazon.aws."
    mod(A + "operators.glue", "GlueJobOperator"); mod(A + "operators.glue_crawler", "GlueCrawlerOperator"); mod(A + "operators.athena", "AthenaOperator"); mod(A + "operators.redshift_data", "RedshiftDataOperator"); mod(A + "operators.sns", "SnsPublishOperator")
    mod(A + "operators.lambda_function", "LambdaInvokeFunctionOperator"); mod(A + "operators.emr", "EmrServerlessStartJobOperator"); mod(A + "operators.step_function", "StepFunctionStartExecutionOperator")
    mod(A + "sensors.s3", "S3KeySensor"); mod(A + "hooks.s3", "S3Hook"); mod(A + "notifications.sns", "SnsNotifier")
    mod("pendulum", "DateTime", datetime=_p_datetime, parse=_p_parse, duration=_dt.timedelta, timezone=lambda n: ZoneInfo(n) if n != "UTC" else _dt.timezone.utc)

def _cron(s):
    a = {"@hourly": "0 * * * *", "@daily": "0 0 * * *", "@weekly": "0 0 * * 0", "@monthly": "0 0 1 * *"}
    return a.get(s, " ".join(s.split())) if isinstance(s, str) else (s.cron if isinstance(s, _TT) else None)
def _tz(d): return d.schedule.timezone if isinstance(d.schedule, _TT) else str(getattr(d.start_date, "tzinfo", None) or "UTC")

def practice(src, checks, runspec):
    """Run a learner's code. Returns JSON for the page."""
    import io, traceback, contextlib
    _reset(); _w.parse_var = False; _install(); ns = {"__name__": "__practice__"}; buf = io.StringIO(); res = {"ok": False, "checks": [], "graphs": [], "out": "", "err": None}
    with contextlib.redirect_stdout(buf):
        try: exec(compile(src, "your_dag.py", "exec"), ns)
        except Exception as e:
            tb = [f for f in traceback.extract_tb(e.__traceback__) if f.filename == "your_dag.py"]
            ln = e.lineno if isinstance(e, SyntaxError) else tb[-1].lineno if tb else None
            res["err"] = {"type": type(e).__name__, "msg": getattr(e, "msg", None) or str(e), "line": ln}
        dags = dict(_w.dags); d = next(iter(dags.values()), None)
        if res["err"] is None:
            for x in dags.values():
                try: order(x)
                except Exception as e: res["err"] = {"type": type(e).__name__, "msg": str(e), "line": None}
        if res["err"] is None:
            env = dict(ns); env.update(ns=ns, dags=dags, dag=d, src=src, run=lambda dd=None, **k: simulate(dd or d, **k), cron=_cron, tz=_tz, td=_dt.timedelta, dt=_dt, world=_w, re=re, json=json,
                T=lambda i, dd=None: (dd or d).tasks[i], ops=lambda c, dd=None: [t for t in (dd or d).tasks.values() if type(t).__name__ == c], up=lambda i, dd=None: set((dd or d).tasks[i].upstream), down=lambda i, dd=None: set((dd or d).tasks[i].downstream))
            for label, expr, tip in checks:
                try: ok = bool(eval(compile(expr, "check", "eval"), env)); why = ""
                except Exception as e: ok, why = False, f"{type(e).__name__}: {e}"
                res["checks"].append([label, ok, "" if ok else (tip or ""), why])
            res["ok"] = all(c[1] for c in res["checks"])
            for x in list(dags.values())[:4]:
                g = {"id": x.dag_id, "nodes": [[t.task_id, type(t).__name__.replace("_Deco", "@task").replace("_DBranch", "@task.branch").replace("_DShort", "@task.short_circuit").replace("_DSensor", "@task.sensor").replace("_DBash", "@task.bash"), bool(t.mapped)] for t in x.tasks.values()], "edges": [[u, t.task_id] for t in x.tasks.values() for u in t.upstream]}
                try: r = simulate(x, **(eval(runspec, {}) if runspec else {})); g.update(timeline=r.timeline, state=r.state, log=r.log, maps=r.maps)
                except Exception as e: g.update(timeline=[], state="error", log=f"{type(e).__name__}: {e}", maps={})
                res["graphs"].append(g)
    res["out"] = buf.getvalue()[:4000]; return json.dumps(res, default=str)
