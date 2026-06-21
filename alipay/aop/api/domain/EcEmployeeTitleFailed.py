#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcEmployeeTitleFailed(AlipayModel):
    employee_id: Optional[str] = None
    enterprise_id: Optional[str] = None
    message: Optional[str] = None
    title_id: Optional[str] = None
    title_tag: Optional[str] = None
