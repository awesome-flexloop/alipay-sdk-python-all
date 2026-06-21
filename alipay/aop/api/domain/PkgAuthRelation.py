#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PkgAuthRelation(AlipayModel):
    mobile: Optional[str] = None
    open_id: Optional[str] = None
    role: Optional[str] = None
    user_id: Optional[str] = None
