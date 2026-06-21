#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Money import Money
from alipay.aop.api.domain.TuitionISVResult import TuitionISVResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTuitionSchoolcreditConfirmModel(AlipayModel):
    alipay_payment_id: Optional[str] = None
    confirm_amount: Optional[Money] = None
    confirm_result: Optional[TuitionISVResult] = None
    confirm_time: Optional[str] = None
    isv_payment_id: Optional[str] = None
    isv_pid: Optional[str] = None
    pass_through_info: Optional[str] = None
    school_pid: Optional[str] = None
