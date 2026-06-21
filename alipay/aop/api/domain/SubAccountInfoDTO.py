#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SubAccountAndBindDTO import SubAccountAndBindDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubAccountInfoDTO(AlipayModel):
    apply_status: Optional[str] = None
    sub_account_info: Optional[SubAccountAndBindDTO] = None
