#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ExtraInfoVO import ExtraInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RelationCombinedVO(AlipayModel):
    ext_info: Optional[ExtraInfoVO] = None
    head_img: Optional[str] = None
    real_friend: Optional[str] = None
    user_id: Optional[str] = None
    view_name: Optional[str] = None
