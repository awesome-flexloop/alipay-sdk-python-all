#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShopStaffInfo(AlipayModel):
    desc: Optional[str] = None
    name: Optional[str] = None
    picture: Optional[str] = None
