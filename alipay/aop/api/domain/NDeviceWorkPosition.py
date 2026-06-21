#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NDeviceWorkPosition(AlipayModel):
    latitude: Optional[str] = None
    leads_id: Optional[str] = None
    longitude: Optional[str] = None
    out_store_id: Optional[str] = None
