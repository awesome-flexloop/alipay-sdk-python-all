#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MedicineInfo import MedicineInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalMeixinStatusReturnModel(AlipayModel):
    case_no: Optional[str] = None
    company_type: Optional[str] = None
    event_type: Optional[str] = None
    medicine_list: Optional[List[MedicineInfo]] = None
    open_id: Optional[str] = None
    policy_no: Optional[str] = None
    status: Optional[str] = None
    user_id: Optional[str] = None
