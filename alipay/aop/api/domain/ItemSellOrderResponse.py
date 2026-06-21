#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemSellOrderResponse(AlipayModel):
    cps_amount: Optional[str] = None
    create_time: Optional[str] = None
    item_id: Optional[str] = None
    item_instance_id: Optional[str] = None
    item_name: Optional[str] = None
    item_price: Optional[str] = None
    item_type: Optional[str] = None
    merchant_discount_amount: Optional[str] = None
    merchant_order_no: Optional[str] = None
    order_id: Optional[str] = None
    order_scene: Optional[str] = None
    order_status: Optional[str] = None
    pay_commission: Optional[str] = None
    platform_discount_amount: Optional[str] = None
    pre_receipt_amount: Optional[str] = None
    pre_user_fund_amount: Optional[str] = None
    predict_settle_time: Optional[str] = None
    receipt_amount: Optional[str] = None
    refund_cps_amount: Optional[str] = None
    refund_fee: Optional[str] = None
    refund_pay_commission: Optional[str] = None
    remark: Optional[str] = None
    settle_account_no: Optional[str] = None
    settle_account_type: Optional[str] = None
    settle_amount: Optional[str] = None
    settle_time: Optional[str] = None
    trade_no: Optional[str] = None
    user_fund_amount: Optional[str] = None
