#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ClaimReportApplyIdentityMaterials(AlipayModel):
    description: Optional[str] = None
    material_content: Optional[str] = None
    material_type: Optional[str] = None
    pic_urls: Optional[str] = None
