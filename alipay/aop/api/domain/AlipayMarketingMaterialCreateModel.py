#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MaterialField import MaterialField
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingMaterialCreateModel(AlipayModel):
    material_fields: Optional[List[MaterialField]] = None
    material_name: Optional[str] = None
    material_spec_id: Optional[str] = None
    out_biz_no: Optional[str] = None
