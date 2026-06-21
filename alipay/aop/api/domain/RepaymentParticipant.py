#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RepaymentBankcardExtInfo import RepaymentBankcardExtInfo
from alipay.aop.api.domain.RepaymentParticipantExtInfo import RepaymentParticipantExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RepaymentParticipant(AlipayModel):
    bankcard_ext_info: Optional[RepaymentBankcardExtInfo] = None
    ext_info: Optional[RepaymentParticipantExtInfo] = None
    identity: Optional[str] = None
    identity_type: Optional[str] = None
    name: Optional[str] = None
