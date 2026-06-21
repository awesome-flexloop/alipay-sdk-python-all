#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MedicareVO import MedicareVO
from alipay.aop.api.domain.RefundItemVO import RefundItemVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RefundOrderDetailVO(AlipayModel):
    amount: Optional[str] = None
    amount_item: Optional[str] = None
    amount_user: Optional[str] = None
    apply_time: Optional[str] = None
    confirm_time: Optional[str] = None
    delivery_discount_fee: Optional[str] = None
    delivery_fee: Optional[str] = None
    delivery_price: Optional[str] = None
    distance_markup_price: Optional[str] = None
    images: Optional[str] = None
    items: Optional[List[RefundItemVO]] = None
    medicare: Optional[MedicareVO] = None
    mi_amount: Optional[str] = None
    operator_role: Optional[str] = None
    order_no: Optional[str] = None
    packing_fee: Optional[str] = None
    reason: Optional[str] = None
    reason_code: Optional[str] = None
    refund_commission_nos: Optional[str] = None
    refund_msg: Optional[str] = None
    refund_order_no: Optional[str] = None
    refund_status: Optional[str] = None
    refund_type: Optional[str] = None
    refuse_reason: Optional[str] = None
    refuse_reason_code: Optional[str] = None
    success_time: Optional[str] = None
    time_markup_price: Optional[str] = None
