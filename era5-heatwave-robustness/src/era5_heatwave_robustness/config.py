"""Configuration loading and validation for the ERA5 heatwave pipeline."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

try:
    import tomllib
except ModuleNotFoundError:  # pragma: no cover - exercised only on Python 3.10
    import tomli as tomllib  # type: ignore[no-redef]


CONFIG_FILES = {
    "data_request": "data_request.toml",
    "regions": "regions.toml",
    "baselines": "baselines.toml",
    "heatwave_definitions": "heatwave_definitions.toml",
    "paths": "paths.toml",
    "design_matrix": "design_matrix.toml",
    "output_contracts": "output_contracts.toml",
}

NOT_APPLICABLE = "not_applicable"


class ConfigValidationError(ValueError):
    """Raised when one or more committed config files are invalid."""


@dataclass(frozen=True)
class ValidationSummary:
    """Human-readable summary for a successful config validation run."""

    config_dir: Path
    file_count: int
    region_count: int
    baseline_count: int
    definition_family_count: int
    percentile_count: int
    design_slice_count: int
    expanded_combination_count: int
    output_contract_count: int

    def to_text(self) -> str:
        return "\n".join(
            [
                "ERA5 heatwave config validation passed.",
                f"Config directory: {self.config_dir}",
                f"Config files: {self.file_count}",
                f"Regions: {self.region_count}",
                f"Baselines: {self.baseline_count}",
                f"Definition families: {self.definition_family_count}",
                f"Percentiles: {self.percentile_count}",
                f"Design slices: {self.design_slice_count}",
                f"Expanded design combinations: {self.expanded_combination_count}",
                f"Output contracts: {self.output_contract_count}",
            ]
        )


def default_config_dir() -> Path:
    """Return the source-tree config directory used by local commands."""

    cwd_config_dir = Path.cwd() / "configs"
    if cwd_config_dir.exists():
        return cwd_config_dir
    return Path(__file__).resolve().parents[2] / "configs"


def load_config_bundle(config_dir: Path | str | None = None) -> dict[str, Any]:
    """Load all committed config files from ``config_dir``."""

    resolved_config_dir = Path(config_dir) if config_dir is not None else default_config_dir()
    errors: list[str] = []
    bundle: dict[str, Any] = {}

    for key, filename in CONFIG_FILES.items():
        path = resolved_config_dir / filename
        if not path.exists():
            errors.append(f"Missing config file: {path}")
            continue
        try:
            with path.open("rb") as config_file:
                bundle[key] = tomllib.load(config_file)
        except tomllib.TOMLDecodeError as exc:
            errors.append(f"Invalid TOML in {path}: {exc}")

    if errors:
        raise ConfigValidationError(_format_errors(errors))
    return bundle


def validate_config_bundle(config_dir: Path | str | None = None) -> ValidationSummary:
    """Validate config shape and cross-file references."""

    resolved_config_dir = Path(config_dir) if config_dir is not None else default_config_dir()
    bundle = load_config_bundle(resolved_config_dir)
    errors: list[str] = []

    _validate_schema_versions(bundle, errors)
    analysis_years = _validate_data_request(bundle["data_request"], errors)
    region_ids, region_modes = _validate_regions(bundle["regions"], errors)
    baseline_ids = _validate_baselines(bundle["baselines"], analysis_years, errors)
    definition_ids, percentile_ids, family_options = _validate_heatwave_definitions(
        bundle["heatwave_definitions"], errors
    )
    _validate_paths(bundle["paths"], errors)
    design_slice_count, expanded_count = _validate_design_matrix(
        bundle["design_matrix"],
        region_ids,
        region_modes,
        baseline_ids,
        definition_ids,
        percentile_ids,
        family_options,
        errors,
    )
    output_contract_count = _validate_output_contracts(bundle["output_contracts"], errors)

    if errors:
        raise ConfigValidationError(_format_errors(errors))

    return ValidationSummary(
        config_dir=resolved_config_dir,
        file_count=len(CONFIG_FILES),
        region_count=len(region_ids),
        baseline_count=len(baseline_ids),
        definition_family_count=len(definition_ids),
        percentile_count=len(percentile_ids),
        design_slice_count=design_slice_count,
        expanded_combination_count=expanded_count,
        output_contract_count=output_contract_count,
    )


def _validate_schema_versions(bundle: dict[str, Any], errors: list[str]) -> None:
    for key, document in bundle.items():
        if document.get("schema_version") != 1:
            errors.append(f"{key}: schema_version must be 1")


def _validate_data_request(document: dict[str, Any], errors: list[str]) -> tuple[int, int]:
    dataset = _mapping(document, "dataset", "data_request.dataset", errors)
    if dataset.get("name") != "reanalysis-era5-single-levels":
        errors.append("data_request.dataset.name must be reanalysis-era5-single-levels")

    variables = _mapping(document, "variables", "data_request.variables", errors)
    required_variables = _string_list(
        variables.get("required"), "data_request.variables.required", errors
    )
    for variable in ("2m_temperature", "land_sea_mask"):
        if variable not in required_variables:
            errors.append(f"data_request.variables.required must include {variable}")

    domain = _mapping(document, "domain", "data_request.domain", errors)
    north = _number(domain.get("north"), "data_request.domain.north", errors)
    west = _number(domain.get("west"), "data_request.domain.west", errors)
    south = _number(domain.get("south"), "data_request.domain.south", errors)
    east = _number(domain.get("east"), "data_request.domain.east", errors)
    if north is not None and south is not None and north <= south:
        errors.append("data_request.domain.north must be greater than south")
    if west is not None and east is not None and west >= east:
        errors.append("data_request.domain.west must be less than east")
    if any(value is not None and not -180.0 <= value <= 180.0 for value in (west, east)):
        errors.append("data_request.domain east/west values must be within -180..180")
    if any(value is not None and not -90.0 <= value <= 90.0 for value in (north, south)):
        errors.append("data_request.domain north/south values must be within -90..90")

    time = _mapping(document, "time", "data_request.time", errors)
    start_year = _integer(time.get("start_year"), "data_request.time.start_year", errors)
    end_year = _integer(time.get("end_year"), "data_request.time.end_year", errors)
    if start_year is not None and end_year is not None and start_year > end_year:
        errors.append("data_request.time.start_year must be <= end_year")
    if start_year is not None and start_year < 1979:
        errors.append("data_request.time.start_year must be 1979 or later for primary v1")
    _validate_integer_set(
        time.get("months"), set(range(1, 13)), "data_request.time.months", errors
    )
    _validate_integer_set(time.get("days"), set(range(1, 32)), "data_request.time.days", errors)

    daily = _mapping(document, "daily", "data_request.daily", errors)
    if daily.get("window") != "utc_calendar_day":
        errors.append("data_request.daily.window must be utc_calendar_day")

    return (
        start_year if start_year is not None else 0,
        end_year if end_year is not None else 0,
    )


def _validate_regions(
    document: dict[str, Any], errors: list[str]
) -> tuple[set[str], dict[str, set[str]]]:
    regions = _mapping_list(document.get("regions"), "regions.regions", errors)
    ids = _unique_ids(regions, "regions.regions", errors)
    for required_region in ("WCE", "MED", "EEU", "europe_land"):
        if required_region not in ids:
            errors.append(f"regions must include {required_region}")

    region_modes: dict[str, set[str]] = {}
    for region in regions:
        region_id = region.get("id")
        if not isinstance(region_id, str):
            continue
        kind = region.get("kind")
        if kind not in {"ar6_land", "bbox_land"}:
            errors.append(f"regions.{region_id}.kind must be ar6_land or bbox_land")
        if kind == "ar6_land" and not isinstance(region.get("ar6_abbreviation"), str):
            errors.append(f"regions.{region_id}.ar6_abbreviation is required")
        if kind == "bbox_land" and not isinstance(region.get("bbox_id"), str):
            errors.append(f"regions.{region_id}.bbox_id is required")
        modes = set(_string_list(region.get("aggregation_modes"), f"regions.{region_id}.aggregation_modes", errors))
        if not modes:
            errors.append(f"regions.{region_id}.aggregation_modes must not be empty")
        region_modes[region_id] = modes

    return ids, region_modes


def _validate_baselines(
    document: dict[str, Any], analysis_years: tuple[int, int], errors: list[str]
) -> set[str]:
    defaults = _mapping(document, "threshold_defaults", "baselines.threshold_defaults", errors)
    smoothing_days = _integer(
        defaults.get("calendar_day_smoothing_days"),
        "baselines.threshold_defaults.calendar_day_smoothing_days",
        errors,
    )
    if smoothing_days is not None and smoothing_days < 0:
        errors.append("baselines.threshold_defaults.calendar_day_smoothing_days must be >= 0")

    baselines = _mapping_list(document.get("baselines"), "baselines.baselines", errors)
    ids = _unique_ids(baselines, "baselines.baselines", errors)
    if not baselines:
        errors.append("baselines.baselines must not be empty")

    primary_count = 0
    analysis_start, analysis_end = analysis_years
    for baseline in baselines:
        baseline_id = baseline.get("id", "<missing>")
        start_year = _integer(baseline.get("start_year"), f"baselines.{baseline_id}.start_year", errors)
        end_year = _integer(baseline.get("end_year"), f"baselines.{baseline_id}.end_year", errors)
        if start_year is not None and end_year is not None:
            if start_year > end_year:
                errors.append(f"baselines.{baseline_id}.start_year must be <= end_year")
            if end_year - start_year + 1 != 30:
                errors.append(f"baselines.{baseline_id} must cover exactly 30 years")
            if analysis_start and (start_year < analysis_start or end_year > analysis_end):
                errors.append(f"baselines.{baseline_id} must fit inside the analysis years")
        if baseline.get("primary") is True:
            primary_count += 1
    if primary_count != 1:
        errors.append("baselines must define exactly one primary baseline")

    return ids


def _validate_heatwave_definitions(
    document: dict[str, Any], errors: list[str]
) -> tuple[set[str], set[str], dict[str, dict[str, bool]]]:
    percentiles = _mapping_list(
        document.get("percentiles"), "heatwave_definitions.percentiles", errors
    )
    percentile_ids = _unique_ids(percentiles, "heatwave_definitions.percentiles", errors)
    for percentile in percentiles:
        percentile_id = percentile.get("id", "<missing>")
        value = _number(percentile.get("value"), f"heatwave_definitions.{percentile_id}.value", errors)
        if value is not None and not 0.0 < value < 100.0:
            errors.append(f"heatwave_definitions.{percentile_id}.value must be between 0 and 100")

    families = _mapping_list(document.get("families"), "heatwave_definitions.families", errors)
    definition_ids = _unique_ids(families, "heatwave_definitions.families", errors)
    if not families:
        errors.append("heatwave_definitions.families must not be empty")

    family_options: dict[str, dict[str, bool]] = {}
    allowed_metrics = {"TX", "TN", "TG"}
    for family in families:
        family_id = family.get("id")
        if not isinstance(family_id, str):
            continue
        required_metrics = set(
            _string_list(
                family.get("required_daily_metrics"),
                f"heatwave_definitions.{family_id}.required_daily_metrics",
                errors,
            )
        )
        if not required_metrics:
            errors.append(f"heatwave_definitions.{family_id}.required_daily_metrics is required")
        if not required_metrics.issubset(allowed_metrics):
            errors.append(f"heatwave_definitions.{family_id} uses unknown daily metrics")
        uses_baseline = family.get("uses_baseline")
        uses_percentile = family.get("uses_percentile")
        if not isinstance(uses_baseline, bool):
            errors.append(f"heatwave_definitions.{family_id}.uses_baseline must be a bool")
            uses_baseline = False
        if not isinstance(uses_percentile, bool):
            errors.append(f"heatwave_definitions.{family_id}.uses_percentile must be a bool")
            uses_percentile = False
        if family.get("threshold_type") == "absolute_celsius" and not isinstance(
            family.get("absolute_threshold_c"), (int, float)
        ):
            errors.append(f"heatwave_definitions.{family_id}.absolute_threshold_c is required")
        family_options[family_id] = {
            "uses_baseline": uses_baseline,
            "uses_percentile": uses_percentile,
        }

    return definition_ids, percentile_ids, family_options


def _validate_paths(document: dict[str, Any], errors: list[str]) -> None:
    storage = _mapping(document, "storage", "paths.storage", errors)
    expected_formats = {
        "daily_product_format": "netcdf",
        "threshold_product_format": "netcdf",
        "table_format": "parquet",
        "manifest_format": "jsonl",
        "figure_format": "png",
        "report_format": "markdown",
    }
    for key, expected_value in expected_formats.items():
        if storage.get(key) != expected_value:
            errors.append(f"paths.storage.{key} must be {expected_value}")

    for section_name in ("directories", "files", "templates"):
        section = _mapping(document, section_name, f"paths.{section_name}", errors)
        for key, value in section.items():
            if not isinstance(value, str) or not value:
                errors.append(f"paths.{section_name}.{key} must be a non-empty string")
            elif Path(value).is_absolute():
                errors.append(f"paths.{section_name}.{key} must be relative to the project root")


def _validate_design_matrix(
    document: dict[str, Any],
    region_ids: set[str],
    region_modes: dict[str, set[str]],
    baseline_ids: set[str],
    definition_ids: set[str],
    percentile_ids: set[str],
    family_options: dict[str, dict[str, bool]],
    errors: list[str],
) -> tuple[int, int]:
    dimensions = _mapping(document, "dimensions", "design_matrix.dimensions", errors)
    dimension_regions = set(_string_list(dimensions.get("region_ids"), "design_matrix.dimensions.region_ids", errors))
    if dimension_regions != region_ids:
        errors.append("design_matrix.dimensions.region_ids must match configured regions")
    dimension_definitions = set(
        _string_list(
            dimensions.get("definition_family_ids"),
            "design_matrix.dimensions.definition_family_ids",
            errors,
        )
    )
    if not dimension_definitions:
        errors.append("design_matrix.dimensions.definition_family_ids must not be empty")
    unknown_definitions = dimension_definitions - definition_ids
    if unknown_definitions:
        errors.append(
            "design_matrix.dimensions.definition_family_ids references unknown definitions: "
            + ", ".join(sorted(unknown_definitions))
        )

    seasons = _mapping_list(document.get("seasons"), "design_matrix.seasons", errors)
    season_ids = _unique_ids(seasons, "design_matrix.seasons", errors)
    for season in seasons:
        season_id = season.get("id", "<missing>")
        months = _integer_list(season.get("months"), f"design_matrix.{season_id}.months", errors)
        if not months or any(month < 1 or month > 12 for month in months):
            errors.append(f"design_matrix.{season_id}.months must contain months in 1..12")

    dimension_seasons = set(
        _string_list(dimensions.get("season_ids"), "design_matrix.dimensions.season_ids", errors)
    )
    if dimension_seasons != season_ids:
        errors.append("design_matrix.dimensions.season_ids must match configured seasons")

    slices = _mapping_list(document.get("slices"), "design_matrix.slices", errors)
    _unique_ids(slices, "design_matrix.slices", errors)
    expanded_count = 0
    for matrix_slice in slices:
        slice_id = matrix_slice.get("id", "<missing>")
        definition_id = matrix_slice.get("definition_family_id")
        if definition_id not in definition_ids:
            errors.append(f"design_matrix.{slice_id}.definition_family_id is unknown")
            continue
        if definition_id not in dimension_definitions:
            errors.append(
                f"design_matrix.{slice_id}.definition_family_id is not listed in dimensions"
            )
            continue
        options = family_options.get(str(definition_id), {})
        slice_regions = _validate_references(
            matrix_slice.get("region_ids"),
            region_ids,
            f"design_matrix.{slice_id}.region_ids",
            errors,
        )
        slice_seasons = _validate_references(
            matrix_slice.get("season_ids"),
            season_ids,
            f"design_matrix.{slice_id}.season_ids",
            errors,
        )
        slice_modes = _string_list(
            matrix_slice.get("aggregation_modes"),
            f"design_matrix.{slice_id}.aggregation_modes",
            errors,
        )
        for region_id in slice_regions:
            unknown_modes = set(slice_modes) - region_modes.get(region_id, set())
            if unknown_modes:
                errors.append(
                    f"design_matrix.{slice_id} uses unsupported aggregation modes for {region_id}: "
                    + ", ".join(sorted(unknown_modes))
                )
        slice_durations = _integer_list(
            matrix_slice.get("duration_days"),
            f"design_matrix.{slice_id}.duration_days",
            errors,
        )
        if not slice_durations or any(duration <= 0 for duration in slice_durations):
            errors.append(f"design_matrix.{slice_id}.duration_days must be positive")
        slice_baselines = _validate_optional_references(
            matrix_slice.get("baseline_ids"),
            baseline_ids,
            options.get("uses_baseline", False),
            f"design_matrix.{slice_id}.baseline_ids",
            errors,
        )
        slice_percentiles = _validate_optional_references(
            matrix_slice.get("percentile_ids"),
            percentile_ids,
            options.get("uses_percentile", False),
            f"design_matrix.{slice_id}.percentile_ids",
            errors,
        )
        expanded_count += (
            len(slice_regions)
            * len(slice_baselines)
            * len(slice_percentiles)
            * len(slice_durations)
            * len(slice_seasons)
            * len(slice_modes)
        )

    return len(slices), expanded_count


def _validate_output_contracts(document: dict[str, Any], errors: list[str]) -> int:
    outputs = _mapping_list(document.get("outputs"), "output_contracts.outputs", errors)
    ids = _unique_ids(outputs, "output_contracts.outputs", errors)
    required_outputs = {"raw_manifest"}
    for output_id in required_outputs:
        if output_id not in ids:
            errors.append(f"output_contracts must include {output_id}")

    allowed_formats = {"jsonl", "netcdf", "parquet", "png", "markdown"}
    for output in outputs:
        output_id = output.get("id", "<missing>")
        if output.get("format") not in allowed_formats:
            errors.append(f"output_contracts.{output_id}.format is unsupported")
        path_template = output.get("path_template")
        if not isinstance(path_template, str) or not path_template:
            errors.append(f"output_contracts.{output_id}.path_template is required")
        elif Path(path_template).is_absolute():
            errors.append(f"output_contracts.{output_id}.path_template must be relative")
        fields = set(_string_list(output.get("fields"), f"output_contracts.{output_id}.fields", errors))
        key_fields = set(
            _string_list(output.get("key_fields"), f"output_contracts.{output_id}.key_fields", errors)
        )
        if not key_fields:
            errors.append(f"output_contracts.{output_id}.key_fields must not be empty")
        missing_keys = key_fields - fields
        if missing_keys:
            errors.append(
                f"output_contracts.{output_id}.key_fields missing from fields: "
                + ", ".join(sorted(missing_keys))
            )

    return len(outputs)


def _validate_integer_set(
    value: Any, expected_values: set[int], path: str, errors: list[str]
) -> None:
    actual_values = set(_integer_list(value, path, errors))
    if actual_values != expected_values:
        expected = f"{min(expected_values)}..{max(expected_values)}"
        errors.append(f"{path} must contain exactly {expected}")


def _validate_references(
    value: Any, known_ids: set[str], path: str, errors: list[str]
) -> list[str]:
    references = _string_list(value, path, errors)
    if not references:
        errors.append(f"{path} must not be empty")
    for reference in references:
        if reference not in known_ids:
            errors.append(f"{path} references unknown id {reference}")
    return references


def _validate_optional_references(
    value: Any,
    known_ids: set[str],
    required: bool,
    path: str,
    errors: list[str],
) -> list[str]:
    references = _string_list(value, path, errors)
    if not references:
        errors.append(f"{path} must not be empty")
    if required:
        if NOT_APPLICABLE in references:
            errors.append(f"{path} must not contain {NOT_APPLICABLE}")
        for reference in references:
            if reference not in known_ids:
                errors.append(f"{path} references unknown id {reference}")
    else:
        if references != [NOT_APPLICABLE]:
            errors.append(f"{path} must be [{NOT_APPLICABLE!r}]")
    return references


def _mapping(document: dict[str, Any], key: str, path: str, errors: list[str]) -> dict[str, Any]:
    value = document.get(key)
    if not isinstance(value, dict):
        errors.append(f"{path} must be a table")
        return {}
    return value


def _mapping_list(value: Any, path: str, errors: list[str]) -> list[dict[str, Any]]:
    if not isinstance(value, list):
        errors.append(f"{path} must be a list")
        return []
    mappings: list[dict[str, Any]] = []
    for index, item in enumerate(value):
        if not isinstance(item, dict):
            errors.append(f"{path}[{index}] must be a table")
        else:
            mappings.append(item)
    return mappings


def _unique_ids(items: list[dict[str, Any]], path: str, errors: list[str]) -> set[str]:
    ids: set[str] = set()
    for index, item in enumerate(items):
        item_id = item.get("id")
        if not isinstance(item_id, str) or not item_id:
            errors.append(f"{path}[{index}].id must be a non-empty string")
            continue
        if item_id in ids:
            errors.append(f"{path} has duplicate id {item_id}")
        ids.add(item_id)
    return ids


def _string_list(value: Any, path: str, errors: list[str]) -> list[str]:
    if not isinstance(value, list):
        errors.append(f"{path} must be a list of strings")
        return []
    strings: list[str] = []
    for index, item in enumerate(value):
        if not isinstance(item, str) or not item:
            errors.append(f"{path}[{index}] must be a non-empty string")
        else:
            strings.append(item)
    return strings


def _integer_list(value: Any, path: str, errors: list[str]) -> list[int]:
    if not isinstance(value, list):
        errors.append(f"{path} must be a list of integers")
        return []
    integers: list[int] = []
    for index, item in enumerate(value):
        if not isinstance(item, int) or isinstance(item, bool):
            errors.append(f"{path}[{index}] must be an integer")
        else:
            integers.append(item)
    return integers


def _integer(value: Any, path: str, errors: list[str]) -> int | None:
    if not isinstance(value, int) or isinstance(value, bool):
        errors.append(f"{path} must be an integer")
        return None
    return value


def _number(value: Any, path: str, errors: list[str]) -> float | None:
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        errors.append(f"{path} must be a number")
        return None
    return float(value)


def _format_errors(errors: list[str]) -> str:
    return "Config validation failed:\n" + "\n".join(f"- {error}" for error in errors)
