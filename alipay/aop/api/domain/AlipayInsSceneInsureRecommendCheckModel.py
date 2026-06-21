#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsOpenUserDTO import InsOpenUserDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneInsureRecommendCheckModel(AlipayModel):
    insureds: Optional[List[InsOpenUserDTO]] = None
    out_biz_no: Optional[str] = None
    partner_org_id: Optional[str] = None
    recommend_user: Optional[InsOpenUserDTO] = None
    scene_code: Optional[str] = None
    user_client: Optional[str] = None
