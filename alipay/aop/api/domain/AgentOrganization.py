#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AgentOrganization(AlipayModel):
    agent_merchant_id: Optional[str] = None
    cid: Optional[str] = None
    cid_name: Optional[str] = None
