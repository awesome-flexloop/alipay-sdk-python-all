#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsDataAutodamageEstimateConfirmModel import InsDataAutodamageEstimateConfirmModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsDataAutodamageEstimateConfirmModel(AlipayModel):
    biz_type: Optional[str] = None
    commercial_policy_no: Optional[str] = None
    compulsory_policy_no: Optional[str] = None
    engine_no: Optional[str] = None
    estimate_detail_list: Optional[List[InsDataAutodamageEstimateConfirmModel]] = None
    estimate_no: Optional[str] = None
    frame_no: Optional[str] = None
    license_no: Optional[str] = None
    model_brand: Optional[str] = None
    repair_corp_name: Optional[str] = None
    repair_corp_type: Optional[str] = None
    report_no: Optional[str] = None
    survey_no: Optional[str] = None
    total_damage_amount: Optional[str] = None
    total_remain_value: Optional[str] = None
