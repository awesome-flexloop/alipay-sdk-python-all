#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PolicyDetail import PolicyDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Policy(AlipayModel):
    airline_no: Optional[str] = None
    policies: Optional[List[PolicyDetail]] = None
    type: Optional[str] = None
