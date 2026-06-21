#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditPeAcpReputationCreateModel(AlipayModel):
    agent_id: Optional[str] = None
    event_type: Optional[str] = None
    goods_name: Optional[str] = None
    relate_agent_id: Optional[str] = None
    trade_id: Optional[str] = None
