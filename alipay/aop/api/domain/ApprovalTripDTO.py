#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ApprovalCityDTO import ApprovalCityDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApprovalTripDTO(AlipayModel):
    apply_finish_time: Optional[str] = None
    apply_start_time: Optional[str] = None
    destination: Optional[ApprovalCityDTO] = None
    institution_id: Optional[str] = None
    origin: Optional[ApprovalCityDTO] = None
    trip_mode: Optional[str] = None
    trip_way: Optional[str] = None
