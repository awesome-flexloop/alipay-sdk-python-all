#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniAmpeDevicedataCreateModel(AlipayModel):
    device_data: Optional[str] = None
    device_id: Optional[str] = None
    product_id: Optional[str] = None
    user_key: Optional[str] = None
    user_route: Optional[str] = None
