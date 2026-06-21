#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TuitionISVAgentInfoDTO import TuitionISVAgentInfoDTO
from alipay.aop.api.domain.TuitionMoneyDTO import TuitionMoneyDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasOpenAmountPreconsultModel(AlipayModel):
    agent_info: Optional[TuitionISVAgentInfoDTO] = None
    original_amount: Optional[TuitionMoneyDTO] = None
    reference_id: Optional[str] = None
