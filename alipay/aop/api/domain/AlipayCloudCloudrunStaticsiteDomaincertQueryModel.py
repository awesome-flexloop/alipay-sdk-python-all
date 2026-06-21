#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudrunStaticsiteDomaincertQueryModel(AlipayModel):
    assume_token: Optional[str] = None
    domain_name: Optional[str] = None
    env: Optional[str] = None
