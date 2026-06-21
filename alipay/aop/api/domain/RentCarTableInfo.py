#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentCarTableInfo(AlipayModel):
    content: Optional[str] = None
    great: Optional[str] = None
    title: Optional[str] = None
