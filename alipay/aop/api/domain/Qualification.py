#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AnchorInstance import AnchorInstance
from alipay.aop.api.domain.QualInstanceDTO import QualInstanceDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Qualification(AlipayModel):
    anchor_instance: Optional[AnchorInstance] = None
    apply_status: Optional[str] = None
    apply_status_desc: Optional[str] = None
    asset_info: Optional[str] = None
    qual_id: Optional[str] = None
    qualification_instance: Optional[QualInstanceDTO] = None
    template_id: Optional[str] = None
