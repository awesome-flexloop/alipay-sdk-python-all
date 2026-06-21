#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GuaranteeDetail import GuaranteeDetail
from alipay.aop.api.domain.RentCarGuaranteeDetailDescription import RentCarGuaranteeDetailDescription
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GuaranteeService(AlipayModel):
    advance_payment_guarantee: Optional[GuaranteeDetail] = None
    amount: Optional[str] = None
    depreciation_guarantee: Optional[GuaranteeDetail] = None
    guarantee_detail_description: Optional[List[RentCarGuaranteeDetailDescription]] = None
    name: Optional[str] = None
    passenger_guarantee: Optional[GuaranteeDetail] = None
    service_description: Optional[str] = None
    service_exclude_detail: Optional[str] = None
    service_include_detail: Optional[str] = None
    stop_business_guarantee: Optional[GuaranteeDetail] = None
    supplementary_img: Optional[str] = None
    third_party_guarantee: Optional[GuaranteeDetail] = None
    unique_code: Optional[str] = None
    vehicle_damage_guarantee: Optional[GuaranteeDetail] = None
