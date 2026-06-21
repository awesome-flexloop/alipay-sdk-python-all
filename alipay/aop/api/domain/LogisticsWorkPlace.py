#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BusinessAddress import BusinessAddress
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LogisticsWorkPlace(AlipayModel):
    desc: Optional[str] = None
    mini_app_redirect_url: Optional[str] = None
    work_place_address: Optional[BusinessAddress] = None
    work_place_id: Optional[str] = None
    work_place_name: Optional[str] = None
