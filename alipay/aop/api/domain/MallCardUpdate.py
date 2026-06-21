#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MallCardUpdate(AlipayModel):
    balance: Optional[str] = None
    biz_card_no: Optional[str] = None
    external_card_no: Optional[str] = None
    level: Optional[str] = None
    point: Optional[str] = None
