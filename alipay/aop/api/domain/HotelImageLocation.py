#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HotelImageLocation(AlipayModel):
    image_description: Optional[str] = None
    size: Optional[str] = None
    url: Optional[str] = None
    water_mark: Optional[str] = None
