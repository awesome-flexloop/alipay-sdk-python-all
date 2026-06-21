#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrgOperationalAggregateItem(AlipayModel):
    chat_uv: Optional[str] = None
    data_dt: Optional[str] = None
    inter_uv: Optional[str] = None
    org_id: Optional[str] = None
    org_name: Optional[str] = None
    outpatient_penetration_rate: Optional[str] = None
    outpatient_pv: Optional[str] = None
    service_clk_uv: Optional[str] = None
    service_expo_uv: Optional[str] = None
    service_uv_ctr: Optional[str] = None
