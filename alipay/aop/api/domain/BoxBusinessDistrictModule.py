#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BoxBusinessDistrictInfo import BoxBusinessDistrictInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BoxBusinessDistrictModule(AlipayModel):
    business_district_infos: Optional[List[BoxBusinessDistrictInfo]] = None
    module_id: Optional[str] = None
    module_type: Optional[str] = None
