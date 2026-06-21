#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ParticipantInfoDTO import ParticipantInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentServiceInfo(AlipayModel):
    capital_principal: Optional[ParticipantInfoDTO] = None
    invite_principal: Optional[ParticipantInfoDTO] = None
    repayment_amount: Optional[str] = None
    repayment_end_time: Optional[str] = None
    repayment_period: Optional[str] = None
    repayment_period_type: Optional[str] = None
