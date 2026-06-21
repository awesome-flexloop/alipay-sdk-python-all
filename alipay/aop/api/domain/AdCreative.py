#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AdMaterial import AdMaterial
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AdCreative(AlipayModel):
    ad_material_list: Optional[List[AdMaterial]] = None
    ad_name: Optional[str] = None
    group_id: Optional[str] = None
    template_id: Optional[str] = None
