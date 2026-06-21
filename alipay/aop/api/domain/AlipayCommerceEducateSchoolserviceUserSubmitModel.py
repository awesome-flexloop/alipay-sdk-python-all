#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateSchoolserviceUserSubmitModel(AlipayModel):
    open_id: Optional[str] = None
    school_code: Optional[str] = None
    school_name: Optional[str] = None
    source: Optional[str] = None
    user_id: Optional[str] = None
