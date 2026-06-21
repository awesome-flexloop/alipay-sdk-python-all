#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SelfItemOrderBillDetailResponse(AlipayModel):
    certificate_id: Optional[str] = None
    certificate_price: Optional[str] = None
    certificate_status: Optional[str] = None
    fee_category: Optional[str] = None
    isv_alloc_amount: Optional[str] = None
    isv_name: Optional[str] = None
    item_id: Optional[str] = None
    item_type: Optional[str] = None
    merchant_discount_amount: Optional[str] = None
    merchant_verification_no: Optional[str] = None
    mini_app_id: Optional[str] = None
    order_id: Optional[str] = None
    order_scene: Optional[str] = None
    original_price: Optional[str] = None
    pay_commission: Optional[str] = None
    pay_discounted_price: Optional[str] = None
    platform_discount_amount: Optional[str] = None
    platform_service: Optional[str] = None
    platform_service_refund: Optional[str] = None
    pre_cps_amount: Optional[str] = None
    pre_isv_alloc_amount: Optional[str] = None
    pre_merchant_discount_amount: Optional[str] = None
    pre_pay_commission: Optional[str] = None
    pre_platform_discount_amount: Optional[str] = None
    pre_public_alloc_amount: Optional[str] = None
    pre_saas_alloc_amount: Optional[str] = None
    pre_user_fund_amount: Optional[str] = None
    predict_settle_time: Optional[str] = None
    public_alloc_amount: Optional[str] = None
    public_name: Optional[str] = None
    real_receipt_amount: Optional[str] = None
    refund_fee: Optional[str] = None
    refund_isv_alloc_amount: Optional[str] = None
    refund_merchant_discount_amount: Optional[str] = None
    refund_pay_commission: Optional[str] = None
    refund_platform_discount_amount: Optional[str] = None
    refund_public_alloc_amount: Optional[str] = None
    refund_saas_alloc_amount: Optional[str] = None
    refund_service_amount: Optional[str] = None
    saas_alloc_amount: Optional[str] = None
    saas_name: Optional[str] = None
    self_shop_name: Optional[str] = None
    serial_no: Optional[str] = None
    service_amount: Optional[str] = None
    settle_account_no: Optional[str] = None
    settle_account_type: Optional[str] = None
    settle_amount: Optional[str] = None
    settle_batch_id: Optional[str] = None
    settle_rel_shop_id: Optional[str] = None
    settle_status: Optional[str] = None
    settle_time: Optional[str] = None
    trade_no: Optional[str] = None
    use_user_name: Optional[str] = None
    user_fund_amount: Optional[str] = None
    verification_shop_id: Optional[str] = None
    verification_shop_name: Optional[str] = None
    verification_time: Optional[str] = None
    verification_trade_no: Optional[str] = None
