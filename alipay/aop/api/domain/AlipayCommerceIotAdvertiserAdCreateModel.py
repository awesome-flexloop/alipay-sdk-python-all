#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotAdvertiserAdCreateModel(AlipayModel):
    device_sn_list: Optional[str] = None
    device_type: Optional[str] = None
    end_time: Optional[str] = None
    event: Optional[str] = None
    material_id: Optional[str] = None
    plan_name: Optional[str] = None
    start_time: Optional[str] = None
