#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemBenefit(AlipayModel):
    id: Optional[str] = None
    key: Optional[str] = None
    sub_key: Optional[str] = None
    value: Optional[str] = None
