#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApprovalTravelerDTO import ApprovalTravelerDTO
from alipay.aop.api.domain.ApprovalTripDTO import ApprovalTripDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcApprovalCreateModel(AlipayModel):
    apply_finish_time: Optional[str] = None
    apply_start_time: Optional[str] = None
    category: Optional[str] = None
    employee_id: Optional[str] = None
    enterprise_id: Optional[str] = None
    expense_type_sub_category: Optional[str] = None
    institution_id_list: Optional[str] = None
    out_ext: Optional[str] = None
    payment_type: Optional[str] = None
    platform_approval_id: Optional[str] = None
    purpose: Optional[str] = None
    scene: Optional[str] = None
    traveler_list: Optional[List[ApprovalTravelerDTO]] = None
    trip_info_list: Optional[List[ApprovalTripDTO]] = None
