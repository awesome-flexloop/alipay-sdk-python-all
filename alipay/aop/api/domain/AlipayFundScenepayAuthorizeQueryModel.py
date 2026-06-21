#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ScenePayParticipantInfoDTO import ScenePayParticipantInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundScenepayAuthorizeQueryModel(AlipayModel):
    authorization_type: Optional[str] = None
    biz_scene: Optional[str] = None
    business_principal_info: Optional[ScenePayParticipantInfoDTO] = None
    out_agreement_no: Optional[str] = None
    out_biz_no: Optional[str] = None
    principal_info: Optional[ScenePayParticipantInfoDTO] = None
    product_code: Optional[str] = None
    sub_biz_scene: Optional[str] = None
