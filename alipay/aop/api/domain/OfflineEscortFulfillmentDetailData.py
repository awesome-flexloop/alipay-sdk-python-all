#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ClinicInfo import ClinicInfo
from alipay.aop.api.domain.FulfillmentPatientInfo import FulfillmentPatientInfo
from alipay.aop.api.domain.FulfillmentStaffInfo import FulfillmentStaffInfo
from alipay.aop.api.domain.ServiceResult import ServiceResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OfflineEscortFulfillmentDetailData(AlipayModel):
    cancel_reason: Optional[str] = None
    cancel_remark: Optional[str] = None
    cancel_time: Optional[str] = None
    clinic_info: Optional[ClinicInfo] = None
    close_reason: Optional[str] = None
    close_remark: Optional[str] = None
    close_time: Optional[str] = None
    create_time: Optional[str] = None
    finish_time: Optional[str] = None
    patient_info: Optional[FulfillmentPatientInfo] = None
    scheduled_time: Optional[str] = None
    service_end_time: Optional[str] = None
    service_result: Optional[ServiceResult] = None
    service_start_time: Optional[str] = None
    staff_info: Optional[FulfillmentStaffInfo] = None
    update_time: Optional[str] = None
