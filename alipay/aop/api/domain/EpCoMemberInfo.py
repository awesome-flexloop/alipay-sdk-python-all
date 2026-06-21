#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpCoMemberInfo(AlipayModel):
    build_date: Optional[str] = None
    crn: Optional[str] = None
    industry: Optional[str] = None
    legal_representative: Optional[str] = None
    name: Optional[str] = None
    province: Optional[str] = None
    register_capital: Optional[str] = None
    register_capital_text: Optional[str] = None
