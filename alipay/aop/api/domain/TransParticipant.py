#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BankCardExtInfoDTO import BankCardExtInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TransParticipant(AlipayModel):
    bankcard_ext_info: Optional[BankCardExtInfoDTO] = None
    identity: Optional[str] = None
    identity_type: Optional[str] = None
    name: Optional[str] = None
