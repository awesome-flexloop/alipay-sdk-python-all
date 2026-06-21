#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InsObject import InsObject
from alipay.aop.api.domain.InsPerson import InsPerson
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsMarketingProductRecommendModel(AlipayModel):
    biz_data: Optional[str] = None
    ins_object: Optional[InsObject] = None
    scene_code: Optional[str] = None
    source: Optional[str] = None
    stake_holders: Optional[InsPerson] = None
    user: Optional[InsPerson] = None
