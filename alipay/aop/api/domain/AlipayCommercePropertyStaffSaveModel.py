#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.StaffInfoVO import StaffInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommercePropertyStaffSaveModel(AlipayModel):
    action: Optional[str] = None
    list: Optional[List[StaffInfoVO]] = None
