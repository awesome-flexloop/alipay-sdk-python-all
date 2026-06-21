#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AuthResourceContent(AlipayModel):
    award_amount: Optional[str] = None
    group_type: Optional[str] = None
