#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AdMaterialResultDTO import AdMaterialResultDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AdCreativeResult(AlipayModel):
    ad_id: Optional[str] = None
    ad_material_list: Optional[List[AdMaterialResultDTO]] = None
    ad_name: Optional[str] = None
    audit_status: Optional[str] = None
    group_id: Optional[str] = None
    status: Optional[str] = None
    template_name: Optional[str] = None
