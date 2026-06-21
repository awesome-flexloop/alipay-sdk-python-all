#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalInsuranceOrderQueryModel(AlipayModel):
    company_type: Optional[str] = None
    open_id: Optional[str] = None
    pre_settle_no: Optional[str] = None
    source: Optional[str] = None
    trade_no: Optional[str] = None
    trade_type: Optional[str] = None
    user_id: Optional[str] = None
