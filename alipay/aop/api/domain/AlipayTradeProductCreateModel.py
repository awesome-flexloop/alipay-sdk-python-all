#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeProductCreateModel(AlipayModel):
    description: Optional[str] = None
    images: Optional[str] = None
    marketing_features: Optional[str] = None
    metadata: Optional[str] = None
    name: Optional[str] = None
    unit_label: Optional[str] = None
    url: Optional[str] = None
