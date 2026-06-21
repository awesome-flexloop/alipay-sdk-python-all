#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EbikeBindInfo(AlipayModel):
    brand_code: Optional[str] = None
    brand_name: Optional[str] = None
    can_report_riding_distance: Optional[str] = None
    ebike_name: Optional[str] = None
    ebike_no: Optional[str] = None
    ebike_type: Optional[str] = None
    is_bind: Optional[str] = None
