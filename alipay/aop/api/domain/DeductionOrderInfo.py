#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BillFeeInfo import BillFeeInfo
from alipay.aop.api.domain.DamagesInfo import DamagesInfo
from alipay.aop.api.domain.DeductionOrderOnceInfo import DeductionOrderOnceInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeductionOrderInfo(AlipayModel):
    bill_fee_info_list: Optional[List[BillFeeInfo]] = None
    card_id: Optional[str] = None
    certificate_id: Optional[str] = None
    certificate_serial: Optional[str] = None
    damages_info: Optional[DamagesInfo] = None
    deduction_amount: Optional[str] = None
    deduction_cash: Optional[str] = None
    deduction_count: Optional[str] = None
    deduction_fail_reason: Optional[str] = None
    deduction_fail_times: Optional[str] = None
    deduction_order_id: Optional[str] = None
    deduction_order_once_info_list: Optional[List[DeductionOrderOnceInfo]] = None
    deduction_order_type: Optional[str] = None
    deduction_status: Optional[str] = None
    deduction_time: Optional[str] = None
    gmt_create: Optional[str] = None
    merchant_pid: Optional[str] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    original_deduction_order_id: Optional[str] = None
    payment_no: Optional[str] = None
    period: Optional[str] = None
    plan_deduction_time: Optional[str] = None
    platform_discount_price: Optional[str] = None
    redeem_way: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_cash: Optional[str] = None
    refund_time: Optional[str] = None
    sell_rel_shop_id: Optional[str] = None
    sell_shop_id: Optional[str] = None
    shop_id: Optional[str] = None
    sub_order_id: Optional[str] = None
    trade_no: Optional[str] = None
    use_amount: Optional[str] = None
    use_rel_shop_id: Optional[str] = None
    use_shop_name: Optional[str] = None
    user_id: Optional[str] = None
    user_refuse_reason: Optional[str] = None
