#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenInfoDTO(AlipayModel):
    card_no: Optional[str] = None
    expiration_date: Optional[str] = None
    open_status: Optional[str] = None
    open_time: Optional[str] = None
