#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AlipayInsDataDsbRequestImageInfo import AlipayInsDataDsbRequestImageInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsDataDsbEstimateApplyModel(AlipayModel):
    accident_area_id: Optional[str] = None
    car_properties: Optional[str] = None
    case_properties: Optional[str] = None
    commercial_policy_no: Optional[str] = None
    compulsory_policy_no: Optional[str] = None
    engine_no: Optional[str] = None
    estimate_no: Optional[str] = None
    estimate_request_uuid: Optional[str] = None
    frame_no: Optional[str] = None
    garage_type: Optional[str] = None
    image_list: Optional[List[AlipayInsDataDsbRequestImageInfo]] = None
    license_no: Optional[str] = None
    model_brand: Optional[str] = None
    new_car_price: Optional[str] = None
    repair_corp_properties: Optional[str] = None
    report_no: Optional[str] = None
    request_timestamp: Optional[str] = None
    survey_no: Optional[str] = None
