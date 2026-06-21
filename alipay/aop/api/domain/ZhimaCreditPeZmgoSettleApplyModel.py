#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SettleExtraParams import SettleExtraParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditPeZmgoSettleApplyModel(AlipayModel):
    action_type: Optional[str] = None
    agreement_id: Optional[str] = None
    alipay_open_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    out_request_no: Optional[str] = None
    partner_id: Optional[str] = None
    pay_amount: Optional[str] = None
    settle_extend_params: Optional[SettleExtraParams] = None
    total_discount_amount: Optional[str] = None
    total_real_pay_amount: Optional[str] = None
    total_task_count: Optional[str] = None
    withhold_plan_no: Optional[str] = None
