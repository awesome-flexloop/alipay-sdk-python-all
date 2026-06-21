#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentCreditExtInfoDTO(AlipayModel):
    fee_risk_model: Optional[str] = None
    freeze_flag_rent_online: Optional[str] = None
    pre_risk_flag_rent_online: Optional[str] = None
