#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalInsuranceTpatraderegSyncModel(AlipayModel):
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    effect_time: Optional[str] = None
    ext_info: Optional[str] = None
    hospital_branch_code: Optional[str] = None
    hospital_branch_name: Optional[str] = None
    hospital_code: Optional[str] = None
    hospital_name: Optional[str] = None
    name: Optional[str] = None
    open_id: Optional[str] = None
    policy_no: Optional[str] = None
    prod_name: Optional[str] = None
    sign_time: Optional[str] = None
    tpa_id: Optional[str] = None
    user_id: Optional[str] = None
