#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TuitionISVAgentInfoDTO import TuitionISVAgentInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasOpenPreorderCancelModel(AlipayModel):
    agent_info: Optional[TuitionISVAgentInfoDTO] = None
    pre_order_id: Optional[str] = None
