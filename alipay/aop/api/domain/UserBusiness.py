#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserBusiness(AlipayModel):
    access_level: Optional[str] = None
    business_desc: Optional[str] = None
    business_id: Optional[str] = None
    business_name: Optional[str] = None
    business_remark: Optional[str] = None
    business_status: Optional[str] = None
    owner: Optional[str] = None
    user_status: Optional[str] = None
