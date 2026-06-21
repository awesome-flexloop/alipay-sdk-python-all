#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceIsresourceUsertagCreateModel(AlipayModel):
    dt: Optional[str] = None
    tag_level: Optional[str] = None
    tag_level_value: Optional[str] = None
    user_id: Optional[str] = None
    value: Optional[str] = None
