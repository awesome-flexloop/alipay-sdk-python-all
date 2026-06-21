#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsureAdmitDTO import InsureAdmitDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneEcommerceInsureCheckModel(AlipayModel):
    insure_admit_dto_list: Optional[List[InsureAdmitDTO]] = None
    partner_org_id: Optional[str] = None
    product_code: Optional[str] = None
    scene_code: Optional[str] = None
    user_client: Optional[str] = None
