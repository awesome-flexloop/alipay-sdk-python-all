#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndrReferralCodeRequestParamDTO(AlipayModel):
    beneficiary_id: Optional[str] = None
    email: Optional[str] = None
    link_target: Optional[str] = None
