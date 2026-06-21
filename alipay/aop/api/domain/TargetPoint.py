#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TargetKeyValue import TargetKeyValue
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TargetPoint(AlipayModel):
    target_no: Optional[str] = None
    target_no_attributes: Optional[List[TargetKeyValue]] = None
