#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ScenePayToken import ScenePayToken
from alipay.aop.api.domain.UnionCodeExtendParam import UnionCodeExtendParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeScenepayTokenSyncModel(AlipayModel):
    agreement_no: Optional[str] = None
    biz_scene: Optional[str] = None
    product_code: Optional[str] = None
    scene_pay_token: Optional[ScenePayToken] = None
    sub_biz_scene: Optional[str] = None
    union_code_extend_params: Optional[UnionCodeExtendParam] = None
