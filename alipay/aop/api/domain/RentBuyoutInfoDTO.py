#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentBuyoutInfoDTO(AlipayModel):
    buyout_installment_no: Optional[str] = None
    origin_order_id: Optional[str] = None
    pay_notify_url: Optional[str] = None
    sync_pay: Optional[str] = None
