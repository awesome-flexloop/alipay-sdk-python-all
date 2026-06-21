#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskGravityWorkflowCreateModel(AlipayModel):
    auth_feature_tables: Optional[str] = None
    check_sample_tables: Optional[str] = None
    contract_id: Optional[str] = None
    description: Optional[str] = None
    domain_account: Optional[str] = None
    org_info: Optional[str] = None
    project_id: Optional[str] = None
    project_name: Optional[str] = None
    review_history: Optional[str] = None
