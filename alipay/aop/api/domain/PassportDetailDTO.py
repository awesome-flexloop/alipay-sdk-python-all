#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MemberDTO import MemberDTO
from alipay.aop.api.domain.PassAccountDTO import PassAccountDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PassportDetailDTO(AlipayModel):
    company_name: Optional[str] = None
    id: Optional[str] = None
    member: Optional[MemberDTO] = None
    pass_accounts: Optional[List[PassAccountDTO]] = None
    status: Optional[str] = None
