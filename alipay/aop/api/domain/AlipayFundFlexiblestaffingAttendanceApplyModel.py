#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EmployeeCardInfoDTO import EmployeeCardInfoDTO
from alipay.aop.api.domain.InsureAttendDTO import InsureAttendDTO
from alipay.aop.api.domain.InsureInfoDTO import InsureInfoDTO
from alipay.aop.api.domain.InsurePartnerOrganization import InsurePartnerOrganization
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundFlexiblestaffingAttendanceApplyModel(AlipayModel):
    apply_link_type: Optional[str] = None
    biz_scene: Optional[str] = None
    channel: Optional[str] = None
    employee_card_info: Optional[EmployeeCardInfoDTO] = None
    expire_time: Optional[str] = None
    insure_attend: Optional[InsureAttendDTO] = None
    insure_info: Optional[InsureInfoDTO] = None
    insure_type: Optional[str] = None
    job_list: Optional[str] = None
    out_biz_no: Optional[str] = None
    partner_organization: Optional[InsurePartnerOrganization] = None
    product_code: Optional[str] = None
