#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CertBillDetail(AlipayModel):
    alipay_verify_time: Optional[str] = None
    certificate_id: Optional[str] = None
    code: Optional[str] = None
    et_settle_time: Optional[str] = None
    item_id: Optional[str] = None
    item_type: Optional[str] = None
    m_item_id: Optional[str] = None
    m_shop_id: Optional[str] = None
    m_use_order_id: Optional[str] = None
    merchant_discount: Optional[str] = None
    net_income: Optional[str] = None
    order_id: Optional[str] = None
    origin_price: Optional[str] = None
    platform_discount: Optional[str] = None
    real_pay: Optional[str] = None
    sale_price: Optional[str] = None
    scene_name: Optional[str] = None
    settle_account: Optional[str] = None
    settle_amount: Optional[str] = None
    settle_time: Optional[str] = None
    settle_type: Optional[str] = None
    status: Optional[str] = None
    total_alloc_amount: Optional[str] = None
    total_commission_amount: Optional[str] = None
    trade_time: Optional[str] = None
    use_shop_id: Optional[str] = None
    use_shop_name: Optional[str] = None
    verify_op: Optional[str] = None
    verify_op_name: Optional[str] = None
    verify_point_id: Optional[str] = None
    verify_point_name: Optional[str] = None
    verify_time: Optional[str] = None
