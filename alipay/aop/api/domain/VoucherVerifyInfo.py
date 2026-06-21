#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherVerifyInfo(AlipayModel):
    card_no: Optional[str] = None
    expiry_date: Optional[str] = None
    out_item_id: Optional[str] = None
    out_voucher_id: Optional[str] = None
    service_link_url: Optional[str] = None
