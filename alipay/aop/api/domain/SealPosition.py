#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SealPosition(AlipayModel):
    keyword: Optional[str] = None
    page_no: Optional[str] = None
    type: Optional[str] = None
    x: Optional[str] = None
    y: Optional[str] = None
