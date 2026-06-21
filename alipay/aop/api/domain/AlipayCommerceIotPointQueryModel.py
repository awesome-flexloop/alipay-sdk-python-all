#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotPointQueryModel(AlipayModel):
    out_device_point_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
