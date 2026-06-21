#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OnlineShopClasses(AlipayModel):
    platform_name: Optional[str] = None
    store_name: Optional[str] = None
