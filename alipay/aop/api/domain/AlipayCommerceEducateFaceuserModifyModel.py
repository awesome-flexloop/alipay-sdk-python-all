#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TinyFaceUserInfo import TinyFaceUserInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateFaceuserModifyModel(AlipayModel):
    biz_code: Optional[str] = None
    group_id: Optional[str] = None
    user_list: Optional[List[TinyFaceUserInfo]] = None
