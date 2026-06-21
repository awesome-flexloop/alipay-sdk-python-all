#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenXlightCrowd(AlipayModel):
    name: Optional[str] = None
    tag_id: Optional[str] = None
    user_num: Optional[str] = None
    valid_date: Optional[str] = None
