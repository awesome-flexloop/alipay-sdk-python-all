#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudrunStaticsiteIndexpageModifyModel(AlipayModel):
    assume_token: Optional[str] = None
    domain_list: Optional[str] = None
    env: Optional[str] = None
    index_file: Optional[str] = None
