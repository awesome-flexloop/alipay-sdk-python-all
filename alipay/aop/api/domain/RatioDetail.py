#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RatioDetail(AlipayModel):
    area_code: Optional[str] = None
    area_name: Optional[str] = None
    id: Optional[str] = None
    period: Optional[str] = None
    ratio_label: Optional[str] = None
    ratio_val: Optional[str] = None
