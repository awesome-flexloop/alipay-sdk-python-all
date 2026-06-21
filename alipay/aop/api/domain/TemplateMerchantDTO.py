#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TemplateMerchantDTO(AlipayModel):
    brand_id: Optional[str] = None
    brand_id_source: Optional[str] = None
    brand_name: Optional[str] = None
    life_code: Optional[str] = None
    merchant_name: Optional[str] = None
    merchant_tel: Optional[str] = None
