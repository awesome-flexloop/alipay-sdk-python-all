#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudrunStaticsiteRefererModifyModel(AlipayModel):
    assume_token: Optional[str] = None
    enable: Optional[str] = None
    env: Optional[str] = None
    limit_type: Optional[str] = None
    no_refer_access: Optional[str] = None
    refer_list: Optional[str] = None
