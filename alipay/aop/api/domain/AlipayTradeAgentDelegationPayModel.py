#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeAgentDelegationPayModel(AlipayModel):
    agreement_no: Optional[str] = None
    delegation_id: Optional[str] = None
    prepay_id: Optional[str] = None
