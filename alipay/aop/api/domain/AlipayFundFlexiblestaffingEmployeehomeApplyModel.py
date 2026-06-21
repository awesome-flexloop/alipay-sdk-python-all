#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EmployeeCardInfo import EmployeeCardInfo
from alipay.aop.api.domain.ParticipantInfoDTO import ParticipantInfoDTO
from alipay.aop.api.domain.RentServiceInfo import RentServiceInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundFlexiblestaffingEmployeehomeApplyModel(AlipayModel):
    apply_link_type: Optional[str] = None
    back_url: Optional[str] = None
    biz_scene: Optional[str] = None
    channel: Optional[str] = None
    employee_card_info: Optional[EmployeeCardInfo] = None
    expire_time: Optional[str] = None
    out_biz_no: Optional[str] = None
    principal_info: Optional[ParticipantInfoDTO] = None
    product_code: Optional[str] = None
    rent_agreement_info: Optional[RentServiceInfo] = None
