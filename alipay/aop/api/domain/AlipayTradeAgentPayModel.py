#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AgentSignParams import AgentSignParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeAgentPayModel(AlipayModel):
    agreement_no: Optional[str] = None
    agreement_sign_params: Optional[AgentSignParams] = None
    prepay_id: Optional[str] = None
    user_token: Optional[str] = None
    user_token_type: Optional[str] = None
