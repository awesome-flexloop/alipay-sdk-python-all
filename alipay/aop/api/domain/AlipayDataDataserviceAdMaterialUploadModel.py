#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.UploadMaterial import UploadMaterial
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdMaterialUploadModel(AlipayModel):
    action_type: Optional[str] = None
    biz_token: Optional[str] = None
    deal_id: Optional[str] = None
    deal_type: Optional[str] = None
    material_outer_id: Optional[str] = None
    material_unit: Optional[UploadMaterial] = None
    template_id: Optional[str] = None
    upload_type: Optional[str] = None
