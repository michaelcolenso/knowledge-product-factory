from __future__ import annotations

from pydantic import BaseModel

from kpf.schemas.artifact_manifest import ArtifactItem, ArtifactManifest
from kpf.schemas.competitor_map import CompetitorAlternative, CompetitorMap
from kpf.schemas.discovery_report import (
    Community,
    DiscoveryPainPattern,
    DiscoveryReport,
    DiscoverySpendingSignal,
    NicheCandidate,
)
from kpf.schemas.knowledge_base import Contradiction, KnowledgeBase, KnowledgeFact
from kpf.schemas.launch_assets import LaunchAssetItem, LaunchAssets
from kpf.schemas.opportunity_score import OpportunityScore, ScoreBreakdown
from kpf.schemas.outline import Outline, OutlineSection
from kpf.schemas.package_manifest import PackageManifest, PackageTier
from kpf.schemas.pain_map import PainMap, PainPattern
from kpf.schemas.personalization_spec import InputField, PersonalizationSpec
from kpf.schemas.postmortem import Postmortem
from kpf.schemas.product_brief import ProductBrief, SuccessMetrics
from kpf.schemas.run_config import RunConfig, RunConstraints, RunMode
from kpf.schemas.spending_signal import SpendingSignal, SpendingSignalsReport
from kpf.schemas.validation_report import GateVerification, ValidationReport

ARTIFACT_SCHEMAS: dict[str, type[BaseModel]] = {
    "run_config.json": RunConfig,
    "discovery_report.json": DiscoveryReport,
    "spending_signals.json": SpendingSignalsReport,
    "pain_map.json": PainMap,
    "competitor_map.json": CompetitorMap,
    "opportunity_score.json": OpportunityScore,
    "product_brief.json": ProductBrief,
    "outline.json": Outline,
    "knowledge_base.json": KnowledgeBase,
    "artifact_manifest.json": ArtifactManifest,
    "personalization_spec.json": PersonalizationSpec,
    "package_manifest.json": PackageManifest,
    "launch_assets.json": LaunchAssets,
    "validation_report.json": ValidationReport,
    "postmortem.json": Postmortem,
}

__all__ = [
    "ARTIFACT_SCHEMAS",
    "ArtifactItem",
    "ArtifactManifest",
    "Community",
    "CompetitorAlternative",
    "CompetitorMap",
    "Contradiction",
    "DiscoveryPainPattern",
    "DiscoveryReport",
    "DiscoverySpendingSignal",
    "GateVerification",
    "InputField",
    "KnowledgeBase",
    "KnowledgeFact",
    "LaunchAssetItem",
    "LaunchAssets",
    "NicheCandidate",
    "OpportunityScore",
    "Outline",
    "OutlineSection",
    "PackageManifest",
    "PackageTier",
    "PainMap",
    "PainPattern",
    "PersonalizationSpec",
    "Postmortem",
    "ProductBrief",
    "RunConfig",
    "RunConstraints",
    "RunMode",
    "ScoreBreakdown",
    "SpendingSignal",
    "SpendingSignalsReport",
    "SuccessMetrics",
    "ValidationReport",
]
