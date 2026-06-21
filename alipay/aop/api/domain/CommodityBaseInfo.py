#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CommodityBaseInfo(AlipayModel):
    logo: Optional[str] = None
    memo: Optional[str] = None
    name: Optional[str] = None
    service_url: Optional[str] = None
