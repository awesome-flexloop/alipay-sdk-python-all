#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FixCooperationDTO(AlipayModel):
    conclusion: Optional[str] = None
    cooperation_id: Optional[str] = None
    deal_time: Optional[str] = None
    description: Optional[str] = None
    duty_owner_name: Optional[str] = None
    gmt_create: Optional[str] = None
    owner_name: Optional[str] = None
    result: Optional[str] = None
