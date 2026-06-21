#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppJfexportMerchantbillQueryModel(AlipayModel):
    biz_type: Optional[str] = None
    extend_field: Optional[str] = None
    merchant_order_no: Optional[str] = None
