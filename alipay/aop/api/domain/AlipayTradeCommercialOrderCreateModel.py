#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeCommercialOrderCreateModel(AlipayModel):
    customer_id: Optional[str] = None
    page_code: Optional[str] = None
    price_id: Optional[str] = None
    redirect_url: Optional[str] = None
