#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RepaymentParticipantExtInfo import RepaymentParticipantExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DepositPayerInfoDTO(AlipayModel):
    ext_info: Optional[RepaymentParticipantExtInfo] = None
    identity: Optional[str] = None
    identity_type: Optional[str] = None
    name: Optional[str] = None
