#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OperatorContactVO import OperatorContactVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OperatorModifyVO(AlipayModel):
    contacts: Optional[List[OperatorContactVO]] = None
    name: Optional[str] = None
    role_codes: Optional[str] = None
