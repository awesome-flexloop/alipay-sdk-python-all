#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AreaDetail(AlipayModel):
    area_code: Optional[str] = None
    area_name: Optional[str] = None
    area_pv: Optional[str] = None
    area_uv: Optional[str] = None
