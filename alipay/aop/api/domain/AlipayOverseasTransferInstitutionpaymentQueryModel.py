#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTransferInstitutionpaymentQueryModel(AlipayModel):
    biz_scene_type: Optional[str] = None
    institution_keyword: Optional[str] = None
    institution_region: Optional[str] = None
    pass_through_info: Optional[str] = None
