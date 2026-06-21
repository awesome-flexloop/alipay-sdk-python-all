#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.UserDetailDto import UserDetailDto
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateSceneTokenApplyModel(AlipayModel):
    biz_code: Optional[str] = None
    user_detail_info: Optional[UserDetailDto] = None
