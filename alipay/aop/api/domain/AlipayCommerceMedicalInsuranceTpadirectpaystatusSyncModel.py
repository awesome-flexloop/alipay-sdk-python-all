#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsuranceMedicineInfo import InsuranceMedicineInfo
from alipay.aop.api.domain.OutletInfo import OutletInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalInsuranceTpadirectpaystatusSyncModel(AlipayModel):
    claim_application: Optional[str] = None
    code_data: Optional[str] = None
    event_type: Optional[str] = None
    ext_data: Optional[str] = None
    individual_policy_no: Optional[str] = None
    medicine_list: Optional[List[InsuranceMedicineInfo]] = None
    need_self_pay: Optional[str] = None
    open_id: Optional[str] = None
    order_amount: Optional[str] = None
    order_no: Optional[str] = None
    order_time: Optional[str] = None
    order_type: Optional[str] = None
    outlet_info: Optional[OutletInfo] = None
    policy_no: Optional[str] = None
    recipe_image: Optional[str] = None
    refund_amount: Optional[str] = None
    tpa_id: Optional[str] = None
    user_id: Optional[str] = None
