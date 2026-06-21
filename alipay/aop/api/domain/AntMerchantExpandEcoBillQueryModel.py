#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandEcoBillQueryModel(AlipayModel):
    bill_date: Optional[str] = None
    eco_code: Optional[str] = None
    page_num: Optional[str] = None
    shop_code: Optional[str] = None
