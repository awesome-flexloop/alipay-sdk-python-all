#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RentBillRoyaltyDto import RentBillRoyaltyDto
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentBillRoyaltyDetailDto(AlipayModel):
    actual_royalty_amount: Optional[str] = None
    biz_order_id: Optional[str] = None
    invest_id: Optional[str] = None
    period: Optional[str] = None
    rent_royalty_list: Optional[List[RentBillRoyaltyDto]] = None
    royalty_deliver_type: Optional[str] = None
    royalty_id: Optional[str] = None
    royalty_installment_no: Optional[str] = None
    royalty_payment_method: Optional[str] = None
    royalty_payment_method_note: Optional[str] = None
    royalty_time: Optional[str] = None
    royalty_trigger_type: Optional[str] = None
    seller_id: Optional[str] = None
    special_royalty_type: Optional[str] = None
    stage: Optional[str] = None
    trade_no: Optional[str] = None
