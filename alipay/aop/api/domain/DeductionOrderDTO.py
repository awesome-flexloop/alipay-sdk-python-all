#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RefundedRecordListDTO import RefundedRecordListDTO
from alipay.aop.api.domain.SettleInfoListDTO import SettleInfoListDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeductionOrderDTO(AlipayModel):
    actual_deduction_time: Optional[str] = None
    cancel_time: Optional[str] = None
    deduction_amount: Optional[str] = None
    deduction_fail_reason: Optional[str] = None
    deduction_order_no: Optional[str] = None
    deduction_order_status: Optional[str] = None
    deduction_order_type: Optional[str] = None
    deduction_reason: Optional[str] = None
    open_id: Optional[str] = None
    order_no: Optional[str] = None
    pay_channel: Optional[str] = None
    period_num: Optional[str] = None
    plan_deduction_time: Optional[str] = None
    product_no: Optional[str] = None
    refunded_record_list: Optional[List[RefundedRecordListDTO]] = None
    settle_info_list: Optional[List[SettleInfoListDTO]] = None
    smid: Optional[str] = None
    u_open_id: Optional[str] = None
    user_id: Optional[str] = None
