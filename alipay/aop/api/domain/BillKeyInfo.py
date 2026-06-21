#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BillKeyInfo(AlipayModel):
    billkey: Optional[str] = None
    biz_type: Optional[str] = None
    charge_inst: Optional[str] = None
    city: Optional[str] = None
    country: Optional[str] = None
    inst_code: Optional[str] = None
    province: Optional[str] = None
    sub_biz_type: Optional[str] = None
