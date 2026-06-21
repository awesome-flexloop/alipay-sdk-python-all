#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HonorCreditApplyResultDTO(AlipayModel):
    apply_no: Optional[str] = None
    apply_status: Optional[str] = None
    apr: Optional[str] = None
    channel_customer_id: Optional[str] = None
    credit_limit: Optional[str] = None
    day_rate: Optional[str] = None
    limit_expire_date: Optional[str] = None
    limit_type: Optional[str] = None
    out_order_no: Optional[str] = None
    refuse_code: Optional[str] = None
    refuse_control_time: Optional[str] = None
    refuse_msg: Optional[str] = None
    refuse_msg_data: Optional[str] = None
    remain_limit: Optional[str] = None
    total_available_limit: Optional[str] = None
    total_credit_limit: Optional[str] = None
