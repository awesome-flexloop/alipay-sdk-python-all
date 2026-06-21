#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbAdvertSubjectVoucher(AlipayModel):
    brand_name: Optional[str] = None
    city_ids: Optional[str] = None
    merchant_name: Optional[str] = None
    purchase_mode: Optional[str] = None
    voucher_id: Optional[str] = None
    voucher_name: Optional[str] = None
    voucher_type: Optional[str] = None
