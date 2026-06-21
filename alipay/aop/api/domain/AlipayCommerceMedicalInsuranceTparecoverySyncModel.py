#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalInsuranceTparecoverySyncModel(AlipayModel):
    balance_recovery_amount: Optional[str] = None
    balance_recovery_required: Optional[str] = None
    claim_no: Optional[str] = None
    company_type: Optional[str] = None
    open_id: Optional[str] = None
    tpa_id: Optional[str] = None
    user_id: Optional[str] = None
