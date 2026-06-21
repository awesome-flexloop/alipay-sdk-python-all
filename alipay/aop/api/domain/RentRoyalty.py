#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentRoyalty(AlipayModel):
    biz_order_id: Optional[str] = None
    buyer_id: Optional[str] = None
    buyer_open_id: Optional[str] = None
    buyout_repay_time: Optional[str] = None
    buyout_royalty_interest_price: Optional[str] = None
    buyout_royalty_principal_price: Optional[str] = None
    current_buyout_after_price: Optional[str] = None
    current_buyout_price: Optional[str] = None
    expect_royalty_time: Optional[str] = None
    is_current_request: Optional[str] = None
    out_order_id: Optional[str] = None
    period: Optional[str] = None
    repay_time: Optional[str] = None
    repayment_interest_price: Optional[str] = None
    repayment_principal_price: Optional[str] = None
    repayment_time: Optional[str] = None
    repayment_total_price: Optional[str] = None
    royalty_after_price: Optional[str] = None
    royalty_deliver_type: Optional[str] = None
    royalty_installment_no: Optional[str] = None
    royalty_interest_price: Optional[str] = None
    royalty_payment_method: Optional[str] = None
    royalty_payment_method_note: Optional[str] = None
    royalty_price: Optional[str] = None
    royalty_principal_price: Optional[str] = None
    royalty_status: Optional[str] = None
    royalty_time: Optional[str] = None
    royalty_trigger_type: Optional[str] = None
    settle_serial_no: Optional[str] = None
    stage: Optional[str] = None
    trade_no: Optional[str] = None
    type: Optional[str] = None
