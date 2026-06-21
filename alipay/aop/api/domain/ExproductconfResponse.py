#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExproductconfResponse(AlipayModel):
    charge_inst: Optional[str] = None
    chargeinst_name: Optional[str] = None
    chargeoff_inst: Optional[str] = None
    chargeoffinst_name: Optional[str] = None
    city: Optional[str] = None
    extend: Optional[str] = None
    province: Optional[str] = None
    status: Optional[str] = None
