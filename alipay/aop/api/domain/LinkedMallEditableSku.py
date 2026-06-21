#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LinkedMallEditableSku(AlipayModel):
    pic_url: Optional[str] = None
    price: Optional[str] = None
    status: Optional[str] = None
    title: Optional[str] = None
