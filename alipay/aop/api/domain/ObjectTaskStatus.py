#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ObjectTaskStatus(AlipayModel):
    basket_no: Optional[str] = None
    biz_object_no: Optional[str] = None
    number: Optional[str] = None
    status: Optional[str] = None
