#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalInsuranceTpaeventSyncModel(AlipayModel):
    code_value: Optional[str] = None
    event_action: Optional[str] = None
    ext_data: Optional[str] = None
    hospital_branch_code: Optional[str] = None
    hospital_branch_name: Optional[str] = None
    hospital_code: Optional[str] = None
    hospital_name: Optional[str] = None
    individual_policy_no: Optional[str] = None
    open_id: Optional[str] = None
    outlet_code: Optional[str] = None
    outlet_name: Optional[str] = None
    outlet_type: Optional[str] = None
    policy_no: Optional[str] = None
    tpa_id: Optional[str] = None
    user_id: Optional[str] = None
    visit_date: Optional[str] = None
