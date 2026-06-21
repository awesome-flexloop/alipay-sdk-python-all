#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MallUserVerify(AlipayModel):
    status: Optional[str] = None
    type: Optional[str] = None
    user_id: Optional[str] = None
    verify_code: Optional[str] = None
