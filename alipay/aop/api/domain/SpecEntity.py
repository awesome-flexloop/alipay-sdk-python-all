#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SpecEntity(AlipayModel):
    id: Optional[str] = None
    shop_id: Optional[str] = None
    spec_name: Optional[str] = None
    system: Optional[str] = None
