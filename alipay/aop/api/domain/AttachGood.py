#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AttachGood(AlipayModel):
    attach_good_id: Optional[str] = None
    attach_good_name: Optional[str] = None
    attach_good_price: Optional[str] = None
    quantity: Optional[str] = None
