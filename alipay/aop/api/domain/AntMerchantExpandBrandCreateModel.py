#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandBrandCreateModel(AlipayModel):
    brand_chs_name: Optional[str] = None
    brand_eng_name: Optional[str] = None
    carrier_id: Optional[str] = None
    logo_url: Optional[str] = None
