#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.UserSegmentationInfo import UserSegmentationInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserAccessInfo(AlipayModel):
    tel_num: Optional[str] = None
    user_segmentation_info: Optional[List[UserSegmentationInfo]] = None
