#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RentPayInfoDTO import RentPayInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRentOrderInfoSyncModel(AlipayModel):
    buyer_id: Optional[str] = None
    buyer_open_id: Optional[str] = None
    installment_no: Optional[str] = None
    order_id: Optional[str] = None
    pay_channel: Optional[str] = None
    rent_pay_info: Optional[List[RentPayInfoDTO]] = None
    trade_no: Optional[str] = None
