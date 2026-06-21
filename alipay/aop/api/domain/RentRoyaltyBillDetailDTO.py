#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentRoyaltyBillDetailDTO(AlipayModel):
    fund_type: Optional[str] = None
    invest_account_type: Optional[str] = None
    invest_card_no: Optional[str] = None
    period: Optional[str] = None
    royalty_bill_id: Optional[str] = None
    royalty_deliver_type: Optional[str] = None
    royalty_finish_time: Optional[str] = None
    royalty_installment_no: Optional[str] = None
    royalty_price: Optional[str] = None
    stage: Optional[str] = None
    trade_no: Optional[str] = None
