#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecItemInfo import RecItemInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecResultInfo(AlipayModel):
    code: Optional[str] = None
    items: Optional[List[RecItemInfo]] = None
    msg: Optional[str] = None
    position_id: Optional[str] = None
    success: Optional[str] = None
