#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RightNoOpenedList(AlipayModel):
    gift_prod_code: Optional[str] = None
    opened: Optional[str] = None
    right_no: Optional[str] = None
