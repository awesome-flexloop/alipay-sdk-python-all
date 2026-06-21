#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Member import Member
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditUserRoleQueryModel(AlipayModel):
    member: Optional[Member] = None
