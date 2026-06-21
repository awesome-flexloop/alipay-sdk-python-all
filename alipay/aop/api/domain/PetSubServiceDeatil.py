#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PetSubServiceDeatil(AlipayModel):
    actual_time: Optional[str] = None
    amount: Optional[str] = None
    expect_time: Optional[str] = None
    ext_info: Optional[str] = None
    period: Optional[str] = None
    status: Optional[str] = None
    sub_biz_id: Optional[str] = None
