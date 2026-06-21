#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PrivilegeBenefit(AlipayModel):
    benefit_context: Optional[str] = None
    benefit_rule: Optional[str] = None
    benefit_type: Optional[str] = None
    desc: Optional[str] = None
    logo: Optional[str] = None
    out_benefit_id: Optional[str] = None
    priority: Optional[str] = None
    status: Optional[str] = None
    sub_title: Optional[str] = None
    title: Optional[str] = None
    url: Optional[str] = None
