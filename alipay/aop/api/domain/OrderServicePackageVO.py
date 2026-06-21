#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ServicePackageItem import ServicePackageItem
from alipay.aop.api.domain.ServicepackagePatientInfo import ServicepackagePatientInfo
from alipay.aop.api.domain.ServicepackageRefundInfo import ServicepackageRefundInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderServicePackageVO(AlipayModel):
    amount_user: Optional[str] = None
    can_refund: Optional[str] = None
    doctor_team_id: Optional[str] = None
    fulfillment_valid_days: Optional[str] = None
    lead_doctor_id: Optional[str] = None
    order_no: Optional[str] = None
    order_status: Optional[str] = None
    patient_info: Optional[ServicepackagePatientInfo] = None
    pay_time: Optional[str] = None
    refund_info: Optional[ServicepackageRefundInfo] = None
    refund_status: Optional[str] = None
    service_package_id: Optional[str] = None
    service_package_items: Optional[List[ServicePackageItem]] = None
    service_package_name: Optional[str] = None
    service_package_price: Optional[str] = None
    service_package_time: Optional[str] = None
