#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbOrderVoucherModel(AlipayModel):
    expire_date: Optional[str] = None
    funds_voucher_no: Optional[str] = None
    item_id: Optional[str] = None
    refund_reason: Optional[str] = None
    refund_type: Optional[str] = None
    shop_id: Optional[str] = None
    status: Optional[str] = None
    store_id: Optional[str] = None
    ticket_effect_count: Optional[str] = None
    ticket_refunded_count: Optional[str] = None
    ticket_used_count: Optional[str] = None
    voucher_id: Optional[str] = None
