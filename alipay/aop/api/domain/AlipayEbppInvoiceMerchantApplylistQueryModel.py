#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceMerchantApplylistQueryModel(AlipayModel):
    apply_status: Optional[str] = None
    biz_end_time: Optional[str] = None
    biz_start_time: Optional[str] = None
    brand_name: Optional[str] = None
    merchant_id: Optional[str] = None
