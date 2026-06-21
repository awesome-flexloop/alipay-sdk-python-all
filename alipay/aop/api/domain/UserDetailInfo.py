#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.UserProfileDetail import UserProfileDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserDetailInfo(AlipayModel):
    alipay_user_id: Optional[str] = None
    ext_profile_list: Optional[List[UserProfileDetail]] = None
