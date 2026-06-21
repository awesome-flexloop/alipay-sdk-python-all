#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFinancialnetAuthEcsignSealAuthModel(AlipayModel):
    auth_alipay_no: Optional[str] = None
    auth_end_date: Optional[str] = None
    auth_start_date: Optional[str] = None
    seal_id: Optional[str] = None
