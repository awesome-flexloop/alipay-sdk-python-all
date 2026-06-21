#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BrandRegistrationInfo(AlipayModel):
    end_date: Optional[str] = None
    reg_materials: Optional[str] = None
    reg_number: Optional[str] = None
    registrant: Optional[str] = None
    start_date: Optional[str] = None
