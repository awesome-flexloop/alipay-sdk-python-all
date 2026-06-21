#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AddVolunteerReq(AlipayModel):
    agency: Optional[str] = None
    city: Optional[str] = None
    gender: Optional[str] = None
    mobile: Optional[str] = None
    province: Optional[str] = None
    user_id: Optional[str] = None
    user_name: Optional[str] = None
