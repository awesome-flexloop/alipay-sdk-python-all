#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FliggyPoiInfo(AlipayModel):
    biz_code: Optional[str] = None
    msg: Optional[str] = None
    poi_id: Optional[str] = None
    success: Optional[str] = None
