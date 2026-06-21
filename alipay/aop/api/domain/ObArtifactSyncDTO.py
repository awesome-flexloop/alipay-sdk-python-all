#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExemptApprovalProcessDetail import ExemptApprovalProcessDetail
from alipay.aop.api.domain.ScanDetail import ScanDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ObArtifactSyncDTO(AlipayModel):
    artifact_fullname: Optional[str] = None
    artifact_version: Optional[str] = None
    boss_code: Optional[str] = None
    boss_id: Optional[str] = None
    branch_or_tag: Optional[str] = None
    build_id: Optional[str] = None
    commit_id: Optional[str] = None
    create_time: Optional[str] = None
    download_url: Optional[str] = None
    exempt_approval_process_details: Optional[List[ExemptApprovalProcessDetail]] = None
    external_disclosure_process_state: Optional[str] = None
    external_disclosure_process_url: Optional[str] = None
    md_5: Optional[str] = None
    project_name: Optional[str] = None
    publisher: Optional[str] = None
    purpose: Optional[str] = None
    repo_url: Optional[str] = None
    scan_details: Optional[List[ScanDetail]] = None
    size: Optional[str] = None
    tag: Optional[str] = None
    trigger: Optional[str] = None
    type: Optional[str] = None
