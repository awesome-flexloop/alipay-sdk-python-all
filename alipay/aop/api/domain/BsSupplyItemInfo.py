#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BsSupplyItemInfo(AlipayModel):
    item_cover_pic: Optional[str] = None
    item_description: Optional[str] = None
    item_name: Optional[str] = None
