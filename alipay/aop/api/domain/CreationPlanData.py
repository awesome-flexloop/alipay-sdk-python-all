#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreationPlanData(AlipayModel):
    device_sn_list: Optional[str] = None
    end_time: Optional[str] = None
    ext_info: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    id: Optional[str] = None
    material_url: Optional[str] = None
    plan_name: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
