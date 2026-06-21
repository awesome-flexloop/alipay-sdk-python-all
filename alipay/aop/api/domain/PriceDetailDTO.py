#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PriceDetailDTO(AlipayModel):
    price_click_url: Optional[str] = None
    price_title: Optional[str] = None
