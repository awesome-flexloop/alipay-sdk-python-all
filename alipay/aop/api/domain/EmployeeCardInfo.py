#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CardExtendParamsDTO import CardExtendParamsDTO
from alipay.aop.api.domain.ParticipantInfoDTO import ParticipantInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EmployeeCardInfo(AlipayModel):
    card_extend_params: Optional[CardExtendParamsDTO] = None
    employee_card_no: Optional[str] = None
    hire_principal: Optional[ParticipantInfoDTO] = None
    invite_principal: Optional[ParticipantInfoDTO] = None
