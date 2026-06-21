#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemPropertyInfo(AlipayModel):
    property_key: Optional[str] = None
    property_value_list: Optional[str] = None
