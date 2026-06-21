#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PrizeReceiveDetail(AlipayModel):
    send_order_id: Optional[str] = None
    voucher_gmt_create: Optional[str] = None
    voucher_gmt_expired: Optional[str] = None
    voucher_gmt_modified: Optional[str] = None
    voucher_id: Optional[str] = None
    voucher_status: Optional[str] = None
    voucher_template_id: Optional[str] = None
