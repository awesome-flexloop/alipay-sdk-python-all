#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QrCodeRouteGroup(AlipayModel):
    mode: Optional[str] = None
    route_group: Optional[str] = None
    route_url: Optional[str] = None
