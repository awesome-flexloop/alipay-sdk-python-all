#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TuitionISVAgentInfoDTO import TuitionISVAgentInfoDTO
from alipay.aop.api.domain.TuitionISVPayerInfoDTO import TuitionISVPayerInfoDTO
from alipay.aop.api.domain.TuitionISVRequestPaymentInfoDTO import TuitionISVRequestPaymentInfoDTO
from alipay.aop.api.domain.TuitionISVStudentInfoDTO import TuitionISVStudentInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasOpenPreorderCreateModel(AlipayModel):
    agent_info: Optional[TuitionISVAgentInfoDTO] = None
    finish_self_audit: Optional[str] = None
    payer_info: Optional[TuitionISVPayerInfoDTO] = None
    payment_info: Optional[TuitionISVRequestPaymentInfoDTO] = None
    pre_order_id: Optional[str] = None
    student_info: Optional[TuitionISVStudentInfoDTO] = None
