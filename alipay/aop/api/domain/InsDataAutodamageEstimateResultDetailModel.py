#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsDataAutodamageEstimateResultDetailModel(AlipayModel):
    damage_degree: Optional[str] = None
    damage_degree_desc: Optional[str] = None
    damage_type: Optional[str] = None
    damage_type_desc: Optional[str] = None
    hourly_wage: Optional[str] = None
    old_recycle: Optional[str] = None
    origin_images: Optional[str] = None
    parts_cost: Optional[str] = None
    parts_id: Optional[str] = None
    parts_manage_fee: Optional[str] = None
    parts_name: Optional[str] = None
    remain_value: Optional[str] = None
    repair_type: Optional[str] = None
    repair_type_desc: Optional[str] = None
