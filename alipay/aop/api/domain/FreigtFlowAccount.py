#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FreigtFlowAccount(AlipayModel):
    bank_id: Optional[str] = None
    bank_name: Optional[str] = None
    parent_id: Optional[str] = None
    parent_name: Optional[str] = None
