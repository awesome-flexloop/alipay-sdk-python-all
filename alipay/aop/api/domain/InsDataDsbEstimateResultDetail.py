#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsDataDsbEstimateResultDetail(AlipayModel):
    damage_degree: Optional[str] = None
    damage_degree_desc: Optional[str] = None
    damage_type: Optional[str] = None
    damage_type_desc: Optional[str] = None
    hourly_code: Optional[str] = None
    hourly_wage: Optional[str] = None
    oe_code: Optional[str] = None
    old_recycle: Optional[str] = None
    parts_cost: Optional[str] = None
    parts_manage_fee: Optional[str] = None
    parts_name: Optional[str] = None
    remain_value: Optional[str] = None
    repair_type: Optional[str] = None
    repair_type_desc: Optional[str] = None
