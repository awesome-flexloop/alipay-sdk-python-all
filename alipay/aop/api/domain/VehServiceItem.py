#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.VehActivityItem import VehActivityItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VehServiceItem(AlipayModel):
    activity_items: Optional[VehActivityItem] = None
    desc: Optional[str] = None
    key: Optional[str] = None
