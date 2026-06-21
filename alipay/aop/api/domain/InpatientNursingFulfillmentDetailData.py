#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CareInfo import CareInfo
from alipay.aop.api.domain.InpatientNursingPatientInfo import InpatientNursingPatientInfo
from alipay.aop.api.domain.InpatientNursingServiceResult import InpatientNursingServiceResult
from alipay.aop.api.domain.InpatientNursingStaffInfo import InpatientNursingStaffInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InpatientNursingFulfillmentDetailData(AlipayModel):
    arrival_time: Optional[str] = None
    cancel_reason: Optional[str] = None
    cancel_remark: Optional[str] = None
    cancel_time: Optional[str] = None
    care_info: Optional[CareInfo] = None
    completion_time: Optional[str] = None
    create_time: Optional[str] = None
    departure_time: Optional[str] = None
    finish_time: Optional[str] = None
    patient_info: Optional[InpatientNursingPatientInfo] = None
    service_result: Optional[InpatientNursingServiceResult] = None
    staff_info: Optional[InpatientNursingStaffInfo] = None
    update_time: Optional[str] = None
