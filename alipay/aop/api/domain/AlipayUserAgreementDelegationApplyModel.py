#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AccessParams import AccessParams
from alipay.aop.api.domain.Conversation import Conversation
from alipay.aop.api.domain.DelegationParams import DelegationParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAgreementDelegationApplyModel(AlipayModel):
    access_params: Optional[AccessParams] = None
    agent_id: Optional[str] = None
    conversation_history: Optional[List[Conversation]] = None
    delegation_params: Optional[DelegationParams] = None
    external_agreement_no: Optional[str] = None
    personal_product_code: Optional[str] = None
