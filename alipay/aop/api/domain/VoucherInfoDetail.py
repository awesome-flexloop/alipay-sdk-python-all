#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherInfoDetail(AlipayModel):
    description: Optional[str] = None
    expired_time: Optional[str] = None
    id: Optional[str] = None
    name: Optional[str] = None
    status: Optional[str] = None
    valid_time: Optional[str] = None
    value: Optional[str] = None
