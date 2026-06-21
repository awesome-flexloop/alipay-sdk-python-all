#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AddServicesInfo(AlipayModel):
    service_name: Optional[str] = None
    service_price: Optional[str] = None
