#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class People(AlipayModel):
    nick_name: Optional[str] = None
    real_name: Optional[str] = None
    voucher_id: Optional[str] = None
    work_no: Optional[str] = None
