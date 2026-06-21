#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BusinessAddress import BusinessAddress
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsPointWorkModifyModel(AlipayModel):
    desc: Optional[str] = None
    logistics_nfc_id: Optional[str] = None
    new_place_id: Optional[str] = None
    new_place_name: Optional[str] = None
    new_point_id: Optional[str] = None
    new_point_name: Optional[str] = None
    nfc_status: Optional[str] = None
    old_place_id: Optional[str] = None
    old_point_id: Optional[str] = None
    operator_type: Optional[str] = None
    out_place_id: Optional[str] = None
    tenant_code: Optional[str] = None
    work_place_address: Optional[BusinessAddress] = None
    work_point_address: Optional[BusinessAddress] = None
