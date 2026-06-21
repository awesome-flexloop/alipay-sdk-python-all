#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EmployeeInsureDomainEvent import EmployeeInsureDomainEvent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundFlexiblestaffingInsureApplyModel(AlipayModel):
    biz_scene: Optional[str] = None
    channel: Optional[str] = None
    domain_event: Optional[EmployeeInsureDomainEvent] = None
    out_biz_no: Optional[str] = None
    product_code: Optional[str] = None
    scene_code: Optional[str] = None
