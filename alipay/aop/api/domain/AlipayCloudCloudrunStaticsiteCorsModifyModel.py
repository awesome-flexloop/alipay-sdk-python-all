#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudrunStaticsiteCorsModifyModel(AlipayModel):
    access_control_allow_origins: Optional[str] = None
    access_control_max_age: Optional[str] = None
    assume_token: Optional[str] = None
    enable: Optional[str] = None
    env: Optional[str] = None
