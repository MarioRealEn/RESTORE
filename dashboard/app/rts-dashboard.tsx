"use client";

import { type CSSProperties, useEffect, useMemo, useState } from "react";
import {
  Bar,
  BarChart,
  CartesianGrid,
  Cell,
  Legend,
  Line,
  LineChart,
  ResponsiveContainer,
  Scatter,
  ScatterChart,
  Tooltip,
  XAxis,
  YAxis,
  ZAxis,
} from "recharts";

type LayoutName = "spring" | "circular" | "area" | "voltage";
type PlotId =
  | "network"
  | "demand"
  | "generation"
  | "branches"
  | "profiles"
  | "nodal"
  | "reliability"
  | "duration";
type NodeMetric = "load" | "generation" | "voltage" | "area";

type Bus = {
  bus_id: number;
  pd_mw: number;
  qd_mvar: number;
  base_kv: number;
  area: number;
};

type TopologyEdge = {
  from_bus: number;
  to_bus: number;
  circuits: number;
  contains_transformer: boolean;
};

type Generator = {
  bus_id: number;
  pmax_mw: number;
  fuel_type: string;
  unit_code: string;
};

type Branch = {
  branch_id: number;
  from_bus: number;
  to_bus: number;
  rate_a_mva: number;
  is_transformer: boolean;
  parallel_circuit: number;
};

type ReliabilityClass = {
  fuel_type: string;
  unit_capacity_mw: number;
  unit_count: number;
  mttf_hours: number;
  mttr_hours: number;
  total_capacity_mw: number;
  forced_outage_rate: number;
};

type HourlyLoadRow = {
  profile_hour: number;
  week: number;
  day_name: string;
  hour: number;
  season: string;
  day_type: string;
  total_load_mw: number;
};

type DashboardData = {
  metadata: {
    name: string;
    variant: string;
    annual_peak_load_mw: number;
    profile_hours: number;
  };
  summary: {
    buses: number;
    generating_units: number;
    branches: number;
    transformers: number;
    peak_active_load_mw: number;
    installed_capacity_mw: number;
  };
  buses: Bus[];
  generators: Generator[];
  branches: Branch[];
  weekly_peak_load: Array<{ week: number; percent: number }>;
  daily_peak_load: Array<{ day_name: string; percent: number }>;
  hourly_peak_load: Array<Record<string, number | string>>;
  hourly_load_profile: HourlyLoadRow[];
  generation_reliability: ReliabilityClass[];
  topology: {
    edges: TopologyEdge[];
    positions: Record<LayoutName, Record<string, [number, number]>>;
  };
};

const plotOptions: Array<{
  id: PlotId;
  title: string;
  note: string;
  group: string;
}> = [
  {
    id: "network",
    title: "Network topology",
    note: "Buses, circuits and transformers",
    group: "Network",
  },
  {
    id: "demand",
    title: "Bus demand",
    note: "Active and reactive peak load",
    group: "Network",
  },
  {
    id: "generation",
    title: "Generation mix",
    note: "Capacity by bus and fuel",
    group: "Supply",
  },
  {
    id: "branches",
    title: "Branch ratings",
    note: "Circuit thermal limits",
    group: "Network",
  },
  {
    id: "profiles",
    title: "Load profiles",
    note: "Weekly, daily and hourly shapes",
    group: "Time series",
  },
  {
    id: "nodal",
    title: "Nodal time series",
    note: "Unaggregated hourly P/Q by bus",
    group: "Time series",
  },
  {
    id: "duration",
    title: "Load-duration curve",
    note: "Annual and seasonal exceedance",
    group: "Time series",
  },
  {
    id: "reliability",
    title: "Unit reliability",
    note: "Capacity and outage rates",
    group: "Supply",
  },
];

const fuelColors: Record<string, string> = {
  Coal: "#4d5654",
  Hydro: "#338ca3",
  Nuclear: "#756bb1",
  Oil: "#e66b43",
  "Synchronous condenser": "#9b9b92",
  Unknown: "#b3b3aa",
};

const seriesColors = [
  "#0f7771",
  "#ee715d",
  "#756bb1",
  "#d9a441",
  "#338ca3",
  "#3c9b6e",
  "#a75672",
  "#6f7d3b",
  "#d36f20",
  "#496f9a",
  "#8f6543",
  "#555d8d",
  "#ba4d57",
  "#568a5c",
  "#8b6cb0",
  "#2d8380",
  "#a16f24",
  "#5d7181",
  "#c15e83",
  "#7a8248",
  "#436a5e",
  "#b05b36",
  "#6e6e6e",
  "#315a86",
];

function LoadingState() {
  return (
    <main className="loading-shell">
      <div className="loading-mark" />
      <p>Loading the IEEE 24-bus research workspace…</p>
    </main>
  );
}

function NetworkPlot({ data }: { data: DashboardData }) {
  const [layout, setLayout] = useState<LayoutName>("spring");
  const [nodeMetric, setNodeMetric] = useState<NodeMetric>("load");
  const coordinates = useMemo(() => {
    const positions = data.topology.positions[layout];
    const points = Object.values(positions);
    const xs = points.map(([x]) => x);
    const ys = points.map(([, y]) => y);
    const minX = Math.min(...xs);
    const maxX = Math.max(...xs);
    const minY = Math.min(...ys);
    const maxY = Math.max(...ys);
    const xSpan = maxX - minX || 1;
    const ySpan = maxY - minY || 1;
    return Object.fromEntries(
      Object.entries(positions).map(([bus, [x, y]]) => [
        bus,
        [54 + ((x - minX) / xSpan) * 652, 42 + ((maxY - y) / ySpan) * 374],
      ]),
    ) as Record<string, [number, number]>;
  }, [data, layout]);

  const generationByBus = useMemo(() => {
    const capacity = new Map<number, number>();
    data.generators.forEach((generator) => {
      capacity.set(
        generator.bus_id,
        (capacity.get(generator.bus_id) ?? 0) + generator.pmax_mw,
      );
    });
    return capacity;
  }, [data.generators]);
  const nodeValues = data.buses.map((bus) => {
    if (nodeMetric === "load") return bus.pd_mw;
    if (nodeMetric === "generation") return generationByBus.get(bus.bus_id) ?? 0;
    if (nodeMetric === "voltage") return bus.base_kv;
    return bus.area;
  });
  const minMetric = Math.min(...nodeValues);
  const maxMetric = Math.max(...nodeValues);
  const maxActivity = Math.max(
    ...data.buses.map(
      (bus) => bus.pd_mw + (generationByBus.get(bus.bus_id) ?? 0),
    ),
  );
  const metricLabels: Record<NodeMetric, string> = {
    load: "Active load (MW)",
    generation: "Capacity (MW)",
    voltage: "Nominal voltage (kV)",
    area: "RTS area",
  };

  return (
    <article className="plot-card plot-card-wide" id="plot-network">
      <header className="plot-header">
        <div>
          <p className="eyebrow">Topology</p>
          <h2>Network structure</h2>
          <p>Node color and size show active peak demand.</p>
        </div>
        <div className="plot-controls">
          <label className="compact-control">
            <span>Node color</span>
            <select
              value={nodeMetric}
              onChange={(event) => setNodeMetric(event.target.value as NodeMetric)}
            >
              <option value="load">Active load</option>
              <option value="generation">Generation</option>
              <option value="voltage">Voltage</option>
              <option value="area">RTS area</option>
            </select>
          </label>
          <label className="compact-control">
            <span>Layout</span>
            <select
              value={layout}
              onChange={(event) => setLayout(event.target.value as LayoutName)}
            >
              <option value="spring">Spring</option>
              <option value="circular">Circular</option>
              <option value="area">RTS area</option>
              <option value="voltage">Voltage level</option>
            </select>
          </label>
        </div>
      </header>
      <div className="network-frame">
        <svg viewBox="0 0 760 470" role="img" aria-label="IEEE 24-bus network topology">
          {data.topology.edges.map((edge) => {
            const source = coordinates[String(edge.from_bus)];
            const target = coordinates[String(edge.to_bus)];
            return (
              <line
                key={`${edge.from_bus}-${edge.to_bus}`}
                x1={source[0]}
                y1={source[1]}
                x2={target[0]}
                y2={target[1]}
                className={edge.contains_transformer ? "edge transformer" : "edge"}
                strokeWidth={1.5 + edge.circuits * 0.8}
              >
                <title>{`${edge.from_bus}–${edge.to_bus}: ${edge.circuits} circuit(s)`}</title>
              </line>
            );
          })}
          {data.buses.map((bus) => {
            const [x, y] = coordinates[String(bus.bus_id)];
            const generation = generationByBus.get(bus.bus_id) ?? 0;
            const value =
              nodeMetric === "load"
                ? bus.pd_mw
                : nodeMetric === "generation"
                  ? generation
                  : nodeMetric === "voltage"
                    ? bus.base_kv
                    : bus.area;
            const intensity =
              maxMetric === minMetric
                ? 0.5
                : (value - minMetric) / (maxMetric - minMetric);
            const activity = (bus.pd_mw + generation) / maxActivity;
            return (
              <g key={bus.bus_id} className="network-node" transform={`translate(${x} ${y})`}>
                <circle
                  r={12 + Math.sqrt(activity) * 11}
                  style={{ "--metric": intensity } as CSSProperties}
                >
                  <title>{`Bus ${bus.bus_id} · ${metricLabels[nodeMetric]}: ${value.toLocaleString()} · Load: ${bus.pd_mw} MW · Generation: ${generation} MW`}</title>
                </circle>
                <text textAnchor="middle" dominantBaseline="central">{bus.bus_id}</text>
              </g>
            );
          })}
        </svg>
        <div className="network-legend"><span className="line-key" /> Line <span className="transformer-key" /> Transformer</div>
      </div>
    </article>
  );
}

function DemandPlot({ data }: { data: DashboardData }) {
  const [loadBusesOnly, setLoadBusesOnly] = useState(false);
  const buses = loadBusesOnly
    ? data.buses.filter((bus) => bus.pd_mw > 0 || bus.qd_mvar > 0)
    : data.buses;
  return (
    <article className="plot-card" id="plot-demand">
      <header className="plot-header">
        <div>
          <p className="eyebrow">Demand</p>
          <h2>Peak load by bus</h2>
          <p>Hover a bar for active and reactive demand.</p>
        </div>
        <label className="switch-control">
          <input
            type="checkbox"
            checked={loadBusesOnly}
            onChange={(event) => setLoadBusesOnly(event.target.checked)}
          />
          <span>Load buses only</span>
        </label>
      </header>
      <div className="rechart-frame">
        <ResponsiveContainer width="100%" height={390}>
          <BarChart data={buses} margin={{ top: 14, right: 14, left: 8, bottom: 4 }}>
            <CartesianGrid stroke="#d9d8cf" strokeDasharray="3 4" vertical={false} />
            <XAxis dataKey="bus_id" tickLine={false} axisLine={{ stroke: "#9ca6a3" }} />
            <YAxis tickLine={false} axisLine={false} />
            <Tooltip contentStyle={tooltipStyle} cursor={{ fill: "rgba(15,119,113,.06)" }} />
            <Legend />
            <Bar dataKey="pd_mw" name="Active load (MW)" fill="#0f7771" radius={[4, 4, 0, 0]} />
            <Bar dataKey="qd_mvar" name="Reactive load (MVAr)" fill="#ee715d" radius={[4, 4, 0, 0]} />
          </BarChart>
        </ResponsiveContainer>
      </div>
    </article>
  );
}

const tooltipStyle = {
  background: "#182a2d",
  border: "0",
  borderRadius: "10px",
  color: "#fff",
  fontSize: "12px",
};

function GenerationPlot({ data }: { data: DashboardData }) {
  const fuels = ["Coal", "Hydro", "Nuclear", "Oil"];
  const [activeFuels, setActiveFuels] = useState(fuels);
  const capacityByBus = useMemo(() => {
    const rows = new Map<number, Record<string, number>>();
    data.generators
      .filter((generator) => generator.pmax_mw > 0)
      .forEach((generator) => {
        const row = rows.get(generator.bus_id) ?? { bus_id: generator.bus_id };
        row[generator.fuel_type] =
          (row[generator.fuel_type] ?? 0) + generator.pmax_mw;
        rows.set(generator.bus_id, row);
      });
    return [...rows.values()].sort((left, right) => left.bus_id - right.bus_id);
  }, [data.generators]);

  function toggleFuel(fuel: string) {
    setActiveFuels((current) =>
      current.includes(fuel)
        ? current.filter((item) => item !== fuel)
        : [...current, fuel],
    );
  }

  return (
    <article className="plot-card" id="plot-generation">
      <header className="plot-header">
        <div>
          <p className="eyebrow">Supply</p>
          <h2>Installed generation mix</h2>
          <p>Stacked nameplate capacity at each generator bus.</p>
        </div>
        <div className="filter-chips" aria-label="Fuel filters">
          {fuels.map((fuel) => (
            <button
              key={fuel}
              className={activeFuels.includes(fuel) ? "filter-chip active" : "filter-chip"}
              onClick={() => toggleFuel(fuel)}
              style={{ "--fuel-color": fuelColors[fuel] } as CSSProperties}
            >
              {fuel}
            </button>
          ))}
        </div>
      </header>
      <div className="rechart-frame">
        <ResponsiveContainer width="100%" height={390}>
          <BarChart data={capacityByBus} margin={{ top: 14, right: 12, left: 12, bottom: 5 }}>
            <CartesianGrid stroke="#d9d8cf" strokeDasharray="3 4" vertical={false} />
            <XAxis dataKey="bus_id" tickLine={false} axisLine={{ stroke: "#9ca6a3" }} />
            <YAxis
              tickLine={false}
              axisLine={false}
              label={{ value: "Capacity (MW)", angle: -90, position: "insideLeft" }}
            />
            <Tooltip contentStyle={tooltipStyle} cursor={{ fill: "rgba(15,119,113,.06)" }} />
            <Legend />
            {fuels
              .filter((fuel) => activeFuels.includes(fuel))
              .map((fuel) => (
                <Bar
                  key={fuel}
                  dataKey={fuel}
                  stackId="capacity"
                  fill={fuelColors[fuel]}
                  radius={[3, 3, 0, 0]}
                  isAnimationActive={false}
                />
              ))}
          </BarChart>
        </ResponsiveContainer>
      </div>
    </article>
  );
}

function BranchPlot({ data }: { data: DashboardData }) {
  const [equipment, setEquipment] = useState<"all" | "line" | "transformer">("all");
  const branchRows = useMemo(
    () =>
      data.branches
        .filter((branch) =>
          equipment === "all"
            ? true
            : equipment === "transformer"
              ? branch.is_transformer
              : !branch.is_transformer,
        )
        .map((branch) => ({
          ...branch,
          label: `${branch.from_bus}–${branch.to_bus} c${branch.parallel_circuit}`,
          equipment: branch.is_transformer ? "Transformer" : "Line/cable",
        }))
        .sort((left, right) => left.rate_a_mva - right.rate_a_mva),
    [data.branches, equipment],
  );

  return (
    <article className="plot-card" id="plot-branches">
      <header className="plot-header">
        <div>
          <p className="eyebrow">Network limits</p>
          <h2>Branch thermal ratings</h2>
          <p>Every parallel circuit remains a separate observation.</p>
        </div>
        <div className="segmented" aria-label="Equipment filter">
          {(["all", "line", "transformer"] as const).map((value) => (
            <button
              key={value}
              className={equipment === value ? "active" : ""}
              onClick={() => setEquipment(value)}
            >
              {value === "all" ? "All" : value === "line" ? "Lines" : "Transformers"}
            </button>
          ))}
        </div>
      </header>
      <div className="rechart-frame branch-chart">
        <ResponsiveContainer width="100%" height={Math.max(300, branchRows.length * 23)}>
          <BarChart
            data={branchRows}
            layout="vertical"
            margin={{ top: 5, right: 25, left: 10, bottom: 5 }}
          >
            <CartesianGrid stroke="#d9d8cf" strokeDasharray="3 4" horizontal={false} />
            <XAxis type="number" tickLine={false} axisLine={{ stroke: "#9ca6a3" }} />
            <YAxis
              type="category"
              dataKey="label"
              width={72}
              tickLine={false}
              axisLine={false}
              tick={{ fontSize: 10 }}
            />
            <Tooltip contentStyle={tooltipStyle} cursor={{ fill: "rgba(15,119,113,.06)" }} />
            <Bar dataKey="rate_a_mva" name="Rate A (MVA)" radius={[0, 4, 4, 0]} isAnimationActive={false}>
              {branchRows.map((branch) => (
                <Cell
                  key={branch.branch_id}
                  fill={branch.is_transformer ? fuelColors.Oil : "#4f8583"}
                />
              ))}
            </Bar>
          </BarChart>
        </ResponsiveContainer>
      </div>
    </article>
  );
}

function LoadProfilesPlot({ data }: { data: DashboardData }) {
  const [profile, setProfile] = useState<"weekly" | "daily" | "hourly">("weekly");
  const hourlyLines = [
    ["winter_weekday_percent", "Winter weekday", "#287f9b", "0"],
    ["winter_weekend_percent", "Winter weekend", "#287f9b", "6 4"],
    ["summer_weekday_percent", "Summer weekday", "#e66b43", "0"],
    ["summer_weekend_percent", "Summer weekend", "#e66b43", "6 4"],
    ["spring_fall_weekday_percent", "Spring/Fall weekday", "#3c9b6e", "0"],
    ["spring_fall_weekend_percent", "Spring/Fall weekend", "#3c9b6e", "6 4"],
  ];

  return (
    <article className="plot-card" id="plot-profiles">
      <header className="plot-header">
        <div>
          <p className="eyebrow">Time series</p>
          <h2>RTS-79 load multipliers</h2>
          <p>Move between the three components of the synthetic load model.</p>
        </div>
        <div className="segmented" aria-label="Load profile view">
          {(["weekly", "daily", "hourly"] as const).map((value) => (
            <button
              key={value}
              className={profile === value ? "active" : ""}
              onClick={() => setProfile(value)}
            >
              {value[0].toUpperCase() + value.slice(1)}
            </button>
          ))}
        </div>
      </header>
      <div className="rechart-frame">
        <ResponsiveContainer width="100%" height={390}>
          {profile === "daily" ? (
            <BarChart data={data.daily_peak_load} margin={{ top: 15, right: 15, left: 5, bottom: 15 }}>
              <CartesianGrid stroke="#d9d8cf" strokeDasharray="3 4" vertical={false} />
              <XAxis dataKey="day_name" tickLine={false} axisLine={{ stroke: "#9ca6a3" }} />
              <YAxis domain={[0, 105]} tickLine={false} axisLine={false} />
              <Tooltip contentStyle={tooltipStyle} />
              <Bar dataKey="percent" name="Weekly peak (%)" fill="#0f7771" radius={[5, 5, 0, 0]} />
            </BarChart>
          ) : (
            <LineChart
              data={profile === "weekly" ? data.weekly_peak_load : data.hourly_peak_load}
              margin={{ top: 15, right: 22, left: 5, bottom: 8 }}
            >
              <CartesianGrid stroke="#d9d8cf" strokeDasharray="3 4" />
              <XAxis
                dataKey={profile === "weekly" ? "week" : "hour"}
                tickLine={false}
                axisLine={{ stroke: "#9ca6a3" }}
              />
              <YAxis domain={profile === "weekly" ? [65, 102] : [50, 102]} tickLine={false} axisLine={false} />
              <Tooltip contentStyle={tooltipStyle} />
              {profile === "weekly" ? (
                <Line
                  type="monotone"
                  dataKey="percent"
                  name="Annual peak (%)"
                  stroke="#0f7771"
                  strokeWidth={2.6}
                  dot={{ r: 2.5 }}
                  isAnimationActive={false}
                />
              ) : (
                hourlyLines.map(([key, label, color, dash]) => (
                  <Line
                    key={key}
                    type="monotone"
                    dataKey={key}
                    name={label}
                    stroke={color}
                    strokeDasharray={dash}
                    strokeWidth={2}
                    dot={false}
                    isAnimationActive={false}
                  />
                ))
              )}
              {profile === "hourly" && <Legend />}
            </LineChart>
          )}
        </ResponsiveContainer>
      </div>
    </article>
  );
}

type NodalMetric = "active" | "reactive";
type NodalRange = "week" | "full_year";

function csvCell(value: string | number) {
  const text = String(value);
  return /[",\n]/.test(text) ? `"${text.replaceAll('"', '""')}"` : text;
}

function NodalTimeSeriesPlot({ data }: { data: DashboardData }) {
  const largestLoadBuses = useMemo(
    () =>
      [...data.buses]
        .filter((bus) => bus.pd_mw > 0)
        .sort((left, right) => right.pd_mw - left.pd_mw)
        .slice(0, 5)
        .map((bus) => bus.bus_id),
    [data.buses],
  );
  const [selectedBuses, setSelectedBuses] = useState<number[]>(largestLoadBuses);
  const [metric, setMetric] = useState<NodalMetric>("active");
  const [range, setRange] = useState<NodalRange>("week");
  const [week, setWeek] = useState(1);

  const busById = useMemo(
    () => new Map(data.buses.map((bus) => [bus.bus_id, bus])),
    [data.buses],
  );
  const currentRows = useMemo(
    () =>
      range === "week"
        ? data.hourly_load_profile.filter((row) => row.week === week)
        : data.hourly_load_profile,
    [data.hourly_load_profile, range, week],
  );
  const series = useMemo(() => {
    const firstHour = currentRows[0]?.profile_hour ?? 0;
    return currentRows.map((row) => {
      const multiplier = row.total_load_mw / data.metadata.annual_peak_load_mw;
      const values: Record<string, number | string> = {
        profile_hour:
          range === "week" ? row.profile_hour - firstHour : row.profile_hour,
        time_label: `Week ${row.week} · ${row.day_name} · ${String(row.hour).padStart(2, "0")}:00`,
      };
      selectedBuses.forEach((busId) => {
        const bus = busById.get(busId);
        const peak = metric === "active" ? bus?.pd_mw : bus?.qd_mvar;
        values[`bus_${busId}`] = Number(((peak ?? 0) * multiplier).toFixed(6));
      });
      return values;
    });
  }, [
    busById,
    currentRows,
    data.metadata.annual_peak_load_mw,
    metric,
    range,
    selectedBuses,
  ]);
  const timeLabelByHour = useMemo(
    () =>
      new Map(
        series.map((row) => [String(row.profile_hour), String(row.time_label)]),
      ),
    [series],
  );

  function toggleBus(busId: number) {
    setSelectedBuses((current) =>
      current.includes(busId)
        ? current.filter((value) => value !== busId)
        : [...current, busId].sort((left, right) => left - right),
    );
  }

  function downloadNodalCsv() {
    if (selectedBuses.length === 0) return;
    const unit = metric === "active" ? "MW" : "MVAr";
    const rows = [
      [
        "profile_hour",
        "week",
        "day_name",
        "hour",
        "season",
        "day_type",
        "bus_id",
        "quantity",
        "value",
        "unit",
        "load_multiplier",
        "bus_peak_value",
      ].join(","),
    ];
    currentRows.forEach((row) => {
      const multiplier = row.total_load_mw / data.metadata.annual_peak_load_mw;
      selectedBuses.forEach((busId) => {
        const bus = busById.get(busId);
        const peak = metric === "active" ? bus?.pd_mw : bus?.qd_mvar;
        rows.push(
          [
            row.profile_hour,
            row.week,
            row.day_name,
            row.hour,
            row.season,
            row.day_type,
            busId,
            metric === "active" ? "active_load" : "reactive_load",
            ((peak ?? 0) * multiplier).toFixed(6),
            unit,
            multiplier.toFixed(9),
            peak ?? 0,
          ]
            .map(csvCell)
            .join(","),
        );
      });
    });
    const rangeLabel = range === "week" ? `week-${week}` : "full-year";
    downloadBlob(
      new Blob([`${rows.join("\n")}\n`], { type: "text/csv;charset=utf-8" }),
      `ieee24-rts-nodal-${metric}-${rangeLabel}.csv`,
    );
  }

  return (
    <article className="plot-card" id="plot-nodal">
      <header className="plot-header nodal-header">
        <div>
          <p className="eyebrow">Nodal chronology</p>
          <h2>Bus-level load time series</h2>
          <p>
            Exact hourly values derived from each bus peak demand and the RTS-79
            system multiplier.
          </p>
        </div>
        <div className="plot-controls">
          <label className="compact-control">
            <span>Quantity</span>
            <select
              value={metric}
              onChange={(event) => setMetric(event.target.value as NodalMetric)}
            >
              <option value="active">Active load (MW)</option>
              <option value="reactive">Reactive load (MVAr)</option>
            </select>
          </label>
          <label className="compact-control">
            <span>Time range</span>
            <select
              value={range}
              onChange={(event) => setRange(event.target.value as NodalRange)}
            >
              <option value="week">Selected week</option>
              <option value="full_year">Full 8,736 hours</option>
            </select>
          </label>
          {range === "week" && (
            <label className="compact-control">
              <span>Week</span>
              <select
                value={week}
                onChange={(event) => setWeek(Number(event.target.value))}
              >
                {Array.from({ length: 52 }, (_, index) => index + 1).map(
                  (weekNumber) => (
                    <option value={weekNumber} key={weekNumber}>
                      {weekNumber}
                    </option>
                  ),
                )}
              </select>
            </label>
          )}
          <button
            className="secondary-action"
            disabled={selectedBuses.length === 0}
            onClick={downloadNodalCsv}
          >
            Download hourly CSV
          </button>
        </div>
      </header>

      <div className="nodal-picker">
        <div className="nodal-picker-heading">
          <div>
            <strong>Select buses</strong>
            <span>
              {selectedBuses.length} of {data.buses.length} visible ·{" "}
              {currentRows.length.toLocaleString()} hourly values per bus
            </span>
          </div>
          <div className="selection-actions nodal-presets">
            <button onClick={() => setSelectedBuses(largestLoadBuses)}>
              Largest five
            </button>
            <button
              onClick={() =>
                setSelectedBuses(
                  data.buses
                    .filter((bus) => bus.pd_mw > 0 || bus.qd_mvar > 0)
                    .map((bus) => bus.bus_id),
                )
              }
            >
              All load buses
            </button>
            <button onClick={() => setSelectedBuses([])}>Clear</button>
          </div>
        </div>
        <div className="bus-chip-grid">
          {data.buses.map((bus, index) => (
            <button
              key={bus.bus_id}
              className={
                selectedBuses.includes(bus.bus_id)
                  ? "bus-chip selected"
                  : "bus-chip"
              }
              onClick={() => toggleBus(bus.bus_id)}
              style={{ "--series-color": seriesColors[index] } as CSSProperties}
              aria-pressed={selectedBuses.includes(bus.bus_id)}
            >
              <span>Bus {bus.bus_id}</span>
              <small>{bus.pd_mw.toLocaleString()} MW peak</small>
            </button>
          ))}
        </div>
      </div>

      <div className="derivation-note">
        <strong>Derived, proportional series.</strong> Nodal value = bus peak
        demand × system load / 2,850 MW. Every bus therefore shares the same
        temporal shape; these are not measured nodal histories.
      </div>

      {selectedBuses.length === 0 ? (
        <div className="inline-empty-state">
          Select at least one bus to display its hourly values.
        </div>
      ) : (
        <div className="rechart-frame nodal-chart">
          <ResponsiveContainer width="100%" height={470}>
            <LineChart data={series} margin={{ top: 18, right: 24, left: 16, bottom: 12 }}>
              <CartesianGrid stroke="#d9d8cf" strokeDasharray="3 4" />
              <XAxis
                type="number"
                dataKey="profile_hour"
                domain={["dataMin", "dataMax"]}
                tickLine={false}
                axisLine={{ stroke: "#9ca6a3" }}
                label={{
                  value: range === "week" ? "Hour of selected week" : "Profile hour",
                  position: "insideBottom",
                  offset: -8,
                }}
              />
              <YAxis
                tickLine={false}
                axisLine={false}
                width={68}
                label={{
                  value: metric === "active" ? "Active load (MW)" : "Reactive load (MVAr)",
                  angle: -90,
                  position: "insideLeft",
                }}
              />
              <Tooltip
                contentStyle={tooltipStyle}
                labelFormatter={(label) =>
                  timeLabelByHour.get(String(label)) ?? String(label)
                }
              />
              <Legend />
              {selectedBuses.map((busId) => (
                <Line
                  key={busId}
                  type="linear"
                  dataKey={`bus_${busId}`}
                  name={`Bus ${busId}`}
                  stroke={seriesColors[(busId - 1) % seriesColors.length]}
                  strokeWidth={2}
                  dot={false}
                  isAnimationActive={false}
                />
              ))}
            </LineChart>
          </ResponsiveContainer>
        </div>
      )}
    </article>
  );
}

function ReliabilityPlot({ data }: { data: DashboardData }) {
  const reliability = data.generation_reliability.map((row) => ({
    ...row,
    class: `${row.fuel_type} ${row.unit_capacity_mw} MW`,
    forced_outage_percent: row.forced_outage_rate * 100,
  }));

  return (
    <article className="plot-card" id="plot-reliability">
      <header className="plot-header">
        <div>
          <p className="eyebrow">Reliability</p>
          <h2>Generating-unit classes</h2>
          <p>Bubble size indicates the number of units in each RTS-79 class.</p>
        </div>
      </header>
      <div className="rechart-frame">
        <ResponsiveContainer width="100%" height={430}>
          <ScatterChart margin={{ top: 20, right: 32, left: 5, bottom: 10 }}>
            <CartesianGrid stroke="#d9d8cf" strokeDasharray="3 4" />
            <XAxis
              type="number"
              dataKey="unit_capacity_mw"
              name="Unit capacity"
              unit=" MW"
              tickLine={false}
              axisLine={{ stroke: "#9ca6a3" }}
            />
            <YAxis
              type="number"
              dataKey="forced_outage_percent"
              name="Forced-outage rate"
              unit="%"
              tickLine={false}
              axisLine={false}
            />
            <ZAxis type="number" dataKey="unit_count" range={[120, 650]} name="Units" />
            <Tooltip contentStyle={tooltipStyle} cursor={{ strokeDasharray: "3 3" }} />
            <Scatter data={reliability} name="Unit class" isAnimationActive={false}>
              {reliability.map((row) => (
                <Cell key={row.class} fill={fuelColors[row.fuel_type] ?? fuelColors.Unknown} />
              ))}
            </Scatter>
          </ScatterChart>
        </ResponsiveContainer>
      </div>
    </article>
  );
}

function LoadDurationPlot({ data }: { data: DashboardData }) {
  const [season, setSeason] = useState<"all" | "winter" | "summer" | "spring_fall">("all");
  const durationCurve = useMemo(() => {
    const sorted = data.hourly_load_profile
      .filter((row) => season === "all" || row.season === season)
      .map((row) => row.total_load_mw)
      .sort((left, right) => right - left);
    const step = Math.max(1, Math.floor(sorted.length / 260));
    return sorted
      .map((load, index) => ({
        exceedance_percent: (index / Math.max(1, sorted.length - 1)) * 100,
        load_mw: load,
      }))
      .filter((_, index) => index % step === 0 || index === sorted.length - 1);
  }, [data.hourly_load_profile, season]);

  return (
    <article className="plot-card" id="plot-duration">
      <header className="plot-header">
        <div>
          <p className="eyebrow">Time series</p>
          <h2>Load-duration curve</h2>
          <p>Hours ranked from highest to lowest load for adequacy studies.</p>
        </div>
        <label className="compact-control">
          <span>Season</span>
          <select
            value={season}
            onChange={(event) => setSeason(event.target.value as typeof season)}
          >
            <option value="all">Full template</option>
            <option value="winter">Winter</option>
            <option value="summer">Summer</option>
            <option value="spring_fall">Spring / Fall</option>
          </select>
        </label>
      </header>
      <div className="rechart-frame">
        <ResponsiveContainer width="100%" height={390}>
          <LineChart data={durationCurve} margin={{ top: 15, right: 20, left: 12, bottom: 8 }}>
            <CartesianGrid stroke="#d9d8cf" strokeDasharray="3 4" />
            <XAxis
              type="number"
              dataKey="exceedance_percent"
              domain={[0, 100]}
              unit="%"
              tickLine={false}
              axisLine={{ stroke: "#9ca6a3" }}
            />
            <YAxis
              type="number"
              dataKey="load_mw"
              tickLine={false}
              axisLine={false}
              label={{ value: "Load (MW)", angle: -90, position: "insideLeft" }}
            />
            <Tooltip contentStyle={tooltipStyle} />
            <Line
              type="monotone"
              dataKey="load_mw"
              name="Load (MW)"
              stroke="#0f7771"
              strokeWidth={3}
              dot={false}
              isAnimationActive={false}
            />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </article>
  );
}

const exportedStyleProperties = [
  "fill",
  "stroke",
  "stroke-width",
  "stroke-dasharray",
  "opacity",
  "font-family",
  "font-size",
  "font-weight",
  "text-anchor",
  "dominant-baseline",
];

function inlineSvgStyles(source: SVGElement, target: SVGElement) {
  const computed = window.getComputedStyle(source);
  exportedStyleProperties.forEach((property) => {
    const value = computed.getPropertyValue(property);
    if (value) target.style.setProperty(property, value);
  });
  Array.from(source.children).forEach((sourceChild, index) => {
    const targetChild = target.children[index];
    if (sourceChild instanceof SVGElement && targetChild instanceof SVGElement) {
      inlineSvgStyles(sourceChild, targetChild);
    }
  });
}

function downloadBlob(blob: Blob, filename: string) {
  const link = document.createElement("a");
  const url = URL.createObjectURL(blob);
  link.href = url;
  link.download = filename;
  document.body.appendChild(link);
  link.click();
  link.remove();
  window.setTimeout(() => URL.revokeObjectURL(url), 1000);
}

async function exportPlotAsPng(plotId: string, filename: string) {
  const container = document.getElementById(plotId);
  const source = container?.querySelector("svg");
  if (!(source instanceof SVGElement)) {
    throw new Error(`No rendered SVG found for ${plotId}.`);
  }

  const bounds = source.getBoundingClientRect();
  const width = Math.max(640, Math.round(bounds.width));
  const height = Math.max(320, Math.round(bounds.height));
  const clone = source.cloneNode(true) as SVGElement;
  clone.setAttribute("xmlns", "http://www.w3.org/2000/svg");
  clone.setAttribute("width", String(width));
  clone.setAttribute("height", String(height));
  inlineSvgStyles(source, clone);

  const serialized = new XMLSerializer().serializeToString(clone);
  const svgBlob = new Blob([serialized], { type: "image/svg+xml;charset=utf-8" });
  const sourceUrl = URL.createObjectURL(svgBlob);
  const image = new Image();
  image.src = sourceUrl;
  await new Promise<void>((resolve, reject) => {
    image.onload = () => resolve();
    image.onerror = () => reject(new Error(`Could not render ${plotId}.`));
  });

  const scale = 2;
  const canvas = document.createElement("canvas");
  canvas.width = width * scale;
  canvas.height = height * scale;
  const context = canvas.getContext("2d");
  if (!context) throw new Error("Canvas export is unavailable.");
  context.scale(scale, scale);
  context.fillStyle = "#fbfaf5";
  context.fillRect(0, 0, width, height);
  context.drawImage(image, 0, 0, width, height);
  URL.revokeObjectURL(sourceUrl);

  const pngBlob = await new Promise<Blob | null>((resolve) =>
    canvas.toBlob(resolve, "image/png"),
  );
  if (!pngBlob) throw new Error(`Could not encode ${plotId}.`);
  downloadBlob(pngBlob, filename);
}

export function RtsDashboard() {
  const [data, setData] = useState<DashboardData | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [selected, setSelected] = useState<PlotId[]>([
    "network",
    "demand",
    "nodal",
  ]);
  const [exporting, setExporting] = useState(false);
  const [exportMessage, setExportMessage] = useState<string | null>(null);

  useEffect(() => {
    fetch("/data/ieee24-rts.json")
      .then((response) => {
        if (!response.ok) throw new Error("Dashboard data has not been generated.");
        return response.json() as Promise<DashboardData>;
      })
      .then(setData)
      .catch((reason: Error) => setError(reason.message));
  }, []);

  if (error) return <main className="error-shell"><h1>Dashboard data unavailable</h1><p>{error}</p></main>;
  if (!data) return <LoadingState />;

  function togglePlot(plot: PlotId) {
    setSelected((current) => current.includes(plot) ? current.filter((item) => item !== plot) : [...current, plot]);
  }

  async function generateSelectedPlots() {
    if (selected.length === 0 || exporting) return;
    setExporting(true);
    setExportMessage(null);
    try {
      for (const plot of selected) {
        await exportPlotAsPng(`plot-${plot}`, `ieee24-rts-${plot}.png`);
      }
      setExportMessage(
        `${selected.length} plot${selected.length === 1 ? "" : "s"} generated as PNG.`,
      );
    } catch (reason) {
      setExportMessage(
        reason instanceof Error ? reason.message : "Plot export failed.",
      );
    } finally {
      setExporting(false);
    }
  }

  const summaryItems = [
    ["Buses", data.summary.buses],
    ["Generating units", data.summary.generating_units],
    ["Branch circuits", data.summary.branches],
    ["Peak demand", `${data.summary.peak_active_load_mw.toLocaleString()} MW`],
    ["Installed capacity", `${data.summary.installed_capacity_mw.toLocaleString()} MW`],
  ];

  return (
    <main className="dashboard-shell">
      <header className="hero">
        <div>
          <p className="brand"><span>RESTORE</span> / RESEARCH EXPLORER</p>
          <h1>IEEE 24-bus RTS<br /><em>plot workspace</em></h1>
          <p className="hero-copy">Choose the views that answer your current question, compare them in one workspace, then keep only the figures worth exporting.</p>
        </div>
        <div className="dataset-chip"><span className="status-dot" /> Dataset ready<br /><small>RTS-79 · 8,736 hours</small></div>
      </header>

      <section className="summary-strip">
        {summaryItems.map(([label, value]) => <div key={label}><span>{label}</span><strong>{value}</strong></div>)}
      </section>

      <div className="workspace">
        <aside className="plot-picker">
          <div className="picker-heading"><p className="eyebrow">Plot library</p><span>{selected.length} selected</span></div>
          <h2>Build your view</h2>
          <p>Turn plots on or off. Your workspace updates immediately.</p>
          <div className="plot-options">
            {plotOptions.map((option) => (
              <button key={option.id} className={selected.includes(option.id) ? "plot-option selected" : "plot-option"} onClick={() => togglePlot(option.id)}>
                <span className="check-mark">{selected.includes(option.id) ? "✓" : "+"}</span>
                <span><i>{option.group}</i><strong>{option.title}</strong><small>{option.note}</small></span>
              </button>
            ))}
          </div>
          <div className="selection-actions">
            <button onClick={() => setSelected(["network", "demand", "nodal"])}>
              Recommended
            </button>
            <button onClick={() => setSelected(plotOptions.map((option) => option.id))}>
              Select all
            </button>
            <button onClick={() => setSelected([])}>Clear</button>
          </div>
          <div className="picker-note"><strong>Research note</strong><p>Topology layouts are schematic. The source contains no geographic coordinates.</p></div>
        </aside>

        <section className="plot-workspace">
          <div className="workspace-heading">
            <div><p className="eyebrow">Active workspace</p><h2>Your selected plots</h2></div>
            <div className="workspace-actions">
              <span>{selected.length} / {plotOptions.length}</span>
              <button
                className="generate-button"
                disabled={selected.length === 0 || exporting}
                onClick={generateSelectedPlots}
              >
                {exporting ? "Generating…" : "Generate selected PNGs"}
              </button>
            </div>
          </div>
          {exportMessage && <p className="export-message" role="status">{exportMessage}</p>}
          {selected.length === 0 && <div className="empty-state"><span>＋</span><h3>Choose a plot to begin</h3><p>Select a view from the plot library.</p></div>}
          {selected.includes("network") && <NetworkPlot data={data} />}
          {selected.includes("demand") && <DemandPlot data={data} />}
          {selected.includes("generation") && <GenerationPlot data={data} />}
          {selected.includes("branches") && <BranchPlot data={data} />}
          {selected.includes("profiles") && <LoadProfilesPlot data={data} />}
          {selected.includes("nodal") && <NodalTimeSeriesPlot data={data} />}
          {selected.includes("duration") && <LoadDurationPlot data={data} />}
          {selected.includes("reliability") && <ReliabilityPlot data={data} />}
        </section>
      </div>
    </main>
  );
}
