#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DiscountInfoDataDTO(AlipayModel):
    discount_amount: Optional[str] = None
    discount_name: Optional[str] = None
    discount_page_link: Optional[str] = None
    discount_quantity: Optional[str] = None
    external_discount_id: Optional[str] = None
