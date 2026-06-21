#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PassAccountDTO import PassAccountDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PassportInfoDTO(AlipayModel):
    pass_accounts: Optional[List[PassAccountDTO]] = None
    passport_id: Optional[str] = None
    register_from: Optional[str] = None
    register_time: Optional[str] = None
