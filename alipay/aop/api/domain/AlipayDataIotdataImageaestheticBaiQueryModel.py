#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataIotdataImageaestheticBaiQueryModel(AlipayModel):
    biz_id: Optional[str] = None
    image_base_64: Optional[str] = None
    image_url: Optional[str] = None
    trace_id: Optional[str] = None
    type: Optional[str] = None
