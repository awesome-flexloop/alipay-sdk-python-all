#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemProperty(AlipayModel):
    prop_key: Optional[str] = None
    prop_values: Optional[str] = None
