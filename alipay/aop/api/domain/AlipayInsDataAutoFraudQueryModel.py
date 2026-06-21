#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Informant import Informant
from alipay.aop.api.domain.Injured import Injured
from alipay.aop.api.domain.Insured import Insured
from alipay.aop.api.domain.ReportCar import ReportCar
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsDataAutoFraudQueryModel(AlipayModel):
    accident_city: Optional[str] = None
    accident_date: Optional[str] = None
    accident_location: Optional[str] = None
    case_amount: Optional[str] = None
    estimate_damage_amount: Optional[str] = None
    informant: Optional[Informant] = None
    injured_count: Optional[str] = None
    injured_list: Optional[List[Injured]] = None
    insure_city: Optional[str] = None
    insured: Optional[Insured] = None
    policy_no: Optional[str] = None
    report_date: Optional[str] = None
    report_no: Optional[str] = None
    request_no: Optional[str] = None
    scene_type: Optional[str] = None
    subject_car: Optional[ReportCar] = None
    third_party_car_count: Optional[str] = None
    third_party_car_list: Optional[List[ReportCar]] = None
