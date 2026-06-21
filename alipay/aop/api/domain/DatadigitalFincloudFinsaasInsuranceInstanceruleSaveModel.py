#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RuleVO import RuleVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalFincloudFinsaasInsuranceInstanceruleSaveModel(AlipayModel):
    instance_id: Optional[str] = None
    out_tenant_id: Optional[str] = None
    outer_product_id: Optional[str] = None
    rule_items: Optional[List[RuleVO]] = None
