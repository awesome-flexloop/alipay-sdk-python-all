#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcDepartmentUpgradeCancelModel(AlipayModel):
    enterprise_id: Optional[str] = None
    process_id: Optional[str] = None
