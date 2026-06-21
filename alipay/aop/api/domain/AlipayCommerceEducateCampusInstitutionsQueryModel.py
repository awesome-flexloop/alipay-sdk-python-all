#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateCampusInstitutionsQueryModel(AlipayModel):
    city_code: Optional[str] = None
    inst_id: Optional[str] = None
    inst_name: Optional[str] = None
    inst_std_code: Optional[str] = None
    like_property: Optional[str] = None
    province_code: Optional[str] = None
