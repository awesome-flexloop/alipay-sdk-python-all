#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundIdentitypayOrganizationModifyModel(AlipayModel):
    biz_scene: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    member_count: Optional[str] = None
    out_org_address: Optional[str] = None
    out_org_area: Optional[str] = None
    out_org_city: Optional[str] = None
    out_org_id: Optional[str] = None
    out_org_name: Optional[str] = None
    out_org_province: Optional[str] = None
    out_org_street: Optional[str] = None
    product_code: Optional[str] = None
    sub_biz_scene: Optional[str] = None
