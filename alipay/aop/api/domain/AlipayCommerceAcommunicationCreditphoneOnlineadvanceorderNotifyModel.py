#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceAcommunicationCreditphoneOnlineadvanceorderNotifyModel(AlipayModel):
    alipay_online_advance_pay_order_no: Optional[str] = None
    deduction_amount: Optional[str] = None
    evaluate_fail_reason: Optional[str] = None
    evaluate_success: Optional[str] = None
    fine_interest: Optional[str] = None
    handling_fee: Optional[str] = None
    inst_pay_order_no: Optional[str] = None
    interest: Optional[str] = None
    next_retry_time: Optional[str] = None
    pay_link_url: Optional[str] = None
    principal: Optional[str] = None
    total_amount: Optional[str] = None
