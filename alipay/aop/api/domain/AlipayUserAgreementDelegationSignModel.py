#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Conversation import Conversation
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAgreementDelegationSignModel(AlipayModel):
    ai_pay_agreement_no: Optional[str] = None
    conversation_history: Optional[List[Conversation]] = None
    delegation_desc: Optional[str] = None
    delegation_scene: Optional[str] = None
    delegation_tag: Optional[str] = None
    external_delegation_id: Optional[str] = None
    no_pwd_agreement_no: Optional[str] = None
