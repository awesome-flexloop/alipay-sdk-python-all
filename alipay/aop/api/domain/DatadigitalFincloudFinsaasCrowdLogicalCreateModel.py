#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.LogicalRuleCrowdDTO import LogicalRuleCrowdDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalFincloudFinsaasCrowdLogicalCreateModel(AlipayModel):
    logical_rule_crowd_dto: Optional[LogicalRuleCrowdDTO] = None
    operator_id: Optional[str] = None
    operator_name: Optional[str] = None
    organization: Optional[str] = None
    tenant_code: Optional[str] = None
