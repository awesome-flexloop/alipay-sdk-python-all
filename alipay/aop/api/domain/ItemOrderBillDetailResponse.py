#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemOrderBillRefundResponse import ItemOrderBillRefundResponse
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemOrderBillDetailResponse(AlipayModel):
    create_time: Optional[str] = None
    fee_categories: Optional[str] = None
    huabei_technical_service_fee: Optional[str] = None
    isv_alloc_amount: Optional[str] = None
    isv_name: Optional[str] = None
    mini_app_id: Optional[str] = None
    order_id: Optional[str] = None
    order_name: Optional[str] = None
    order_price: Optional[str] = None
    order_status: Optional[str] = None
    out_trade_no: Optional[str] = None
    pay_amount: Optional[str] = None
    pay_commission: Optional[str] = None
    platform_service: Optional[str] = None
    platform_service_refund: Optional[str] = None
    pre_promotion: Optional[str] = None
    predict_settle_time: Optional[str] = None
    public_alloc_amount: Optional[str] = None
    public_name: Optional[str] = None
    receipt_amount: Optional[str] = None
    refund_fee: Optional[str] = None
    refund_fee_list: Optional[List[ItemOrderBillRefundResponse]] = None
    refund_isv_alloc_amount: Optional[str] = None
    refund_pay_commission: Optional[str] = None
    refund_public_alloc_amount: Optional[str] = None
    remark: Optional[str] = None
    rent_funder_commission_amount: Optional[str] = None
    rent_funder_nick_name: Optional[str] = None
    service_type: Optional[str] = None
    settle_status: Optional[str] = None
    settle_time: Optional[str] = None
    settlement_amount: Optional[str] = None
    sub_biz_no: Optional[str] = None
    trade_no: Optional[str] = None
