#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SearchBoxBasicInfo(AlipayModel):
    box_id: Optional[str] = None
    brand_id: Optional[str] = None
    name: Optional[str] = None
    status: Optional[str] = None
    target_appid: Optional[str] = None
