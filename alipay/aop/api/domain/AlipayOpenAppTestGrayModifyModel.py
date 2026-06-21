#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppTestGrayModifyModel(AlipayModel):
    a: Optional[str] = None
    b: Optional[str] = None
    b_param: Optional[str] = None
    c: Optional[str] = None
    d: Optional[str] = None
    e: Optional[str] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
